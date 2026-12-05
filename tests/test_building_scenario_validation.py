"""Regression tests for Task 2 schema and non-calculation validation."""
import copy
import pytest
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'app' / 'utils'))
from scenario_validation import validate_scenario  # noqa: E402

EXAMPLE = json.loads((ROOT / 'data' / 'building_assumptions' / 'example_building_scenario.json').read_text())


def test_example_is_valid():
    assert validate_scenario(EXAMPLE) == []


def test_rejects_reversed_occupied_setpoints():
    case = copy.deepcopy(EXAMPLE)
    case['hvac']['heating_setpoint_c'] = 25
    case['hvac']['cooling_setpoint_c'] = 20
    assert any('cooling_setpoint_c' in error for error in validate_scenario(case))


def test_rejects_small_deadband():
    case = copy.deepcopy(EXAMPLE)
    case['hvac']['heating_setpoint_c'] = 22
    case['hvac']['cooling_setpoint_c'] = 23
    assert any('cooling_setpoint_c' in error for error in validate_scenario(case))


def test_rejects_unrecognized_hvac_type():
    case = copy.deepcopy(EXAMPLE)
    case['hvac']['system_type'] = 'packaged_roftop'
    assert any('system_type' in error for error in validate_scenario(case))


def test_rejects_out_of_range_temperature():
    case = copy.deepcopy(EXAMPLE)
    case['hvac']['heating_setpoint_c'] = 40
    assert any('heating_setpoint_c' in error for error in validate_scenario(case))


def test_rejects_occupancy_above_maximum():
    case = copy.deepcopy(EXAMPLE)
    case['occupancy']['typical_occupants'] = 40
    assert any('typical_occupants' in error for error in validate_scenario(case))


def test_rejects_infiltration_without_basis():
    case = copy.deepcopy(EXAMPLE)
    case['envelope']['infiltration_rate_ach'] = 0.5
    assert any('infiltration_basis' in error for error in validate_scenario(case))


def test_rejects_degree_days_without_base_temperature():
    case = copy.deepcopy(EXAMPLE)
    case['climate']['heating_degree_days_c_days'] = 2000
    assert any('heating_degree_day_base_c' in error for error in validate_scenario(case))


def test_rejects_capacity_without_numbers_if_specified():
    case = copy.deepcopy(EXAMPLE)
    case['hvac']['capacity']['sizing_mode'] = 'specified'
    assert any('capacity' in error for error in validate_scenario(case))


def test_accepts_optional_review_pending_fields_as_null():
    assert validate_scenario(EXAMPLE) == []



def test_rejects_unknown_building_type():
    case = copy.deepcopy(EXAMPLE)
    case['building_type'] = 'office_typo'
    assert validate_scenario(case)


def test_rejects_short_schedule():
    case = copy.deepcopy(EXAMPLE)
    case['lighting']['schedule']['weekday'].pop()
    assert validate_scenario(case)


def test_rejects_invalid_hourly_fraction():
    case = copy.deepcopy(EXAMPLE)
    case['equipment']['schedule']['holiday'][0] = 1.1
    assert validate_scenario(case)


def test_requires_holiday_schedule():
    case = copy.deepcopy(EXAMPLE)
    del case['lighting']['schedule']['holiday']
    assert validate_scenario(case)


def test_rejects_mixed_equipment_methods():
    case = copy.deepcopy(EXAMPLE)
    case['equipment']['items'] = []
    assert validate_scenario(case)


def test_rejects_invalid_load_factor():
    case = copy.deepcopy(EXAMPLE)
    case['equipment']['load_factor'] = -0.1
    assert validate_scenario(case)


def test_rejects_negative_standby():
    case = copy.deepcopy(EXAMPLE)
    case['equipment']['standby_power_density_w_m2'] = -1
    assert validate_scenario(case)


def test_accepts_quantity_method():
    case = copy.deepcopy(EXAMPLE)
    case['equipment'] = {'method': 'quantity_based', 'items': [
        {'category': 'computer', 'quantity': 2, 'connected_power_w_per_unit': 100,
         'standby_power_w_per_unit': 2, 'load_factor': 0.5,
         'schedule': case['lighting']['schedule']}]}
    assert validate_scenario(case) == []


def test_residential_appliances_and_bedrooms():
    case = copy.deepcopy(EXAMPLE)
    case['building_type'] = 'single_family_residential'
    case['equipment'] = {'method': 'annual_appliances', 'appliances': [
        {'category': 'refrigerator', 'annual_energy_kwh': 300,
         'schedule': case['lighting']['schedule']}]}
    assert validate_scenario(case)
    case['geometry']['number_of_bedrooms'] = 3
    assert validate_scenario(case) == []
    case['building_type'] = 'small_office'
    del case['geometry']['number_of_bedrooms']
    assert validate_scenario(case)


def test_rejects_conflicting_lighting_controls():
    case = copy.deepcopy(EXAMPLE)
    case['lighting']['controls'] = ['none', 'daylight_dimming']
    assert validate_scenario(case)


@pytest.mark.parametrize('typical,maximum', [(40.0,30),(40,30.0),(40.0,30.0)])
def test_rejects_float_occupancy_above_maximum(typical, maximum):
    case = copy.deepcopy(EXAMPLE)
    case['occupancy'].update(typical_occupants=typical, maximum_occupants=maximum)
    assert any('cannot exceed' in error for error in validate_scenario(case))


def test_accepts_whole_float_occupancy():
    case = copy.deepcopy(EXAMPLE)
    case['occupancy'].update(typical_occupants=25.0, maximum_occupants=30.0)
    assert validate_scenario(case) == []


@pytest.mark.parametrize('value', [float('nan'), float('inf'), float('-inf')])
@pytest.mark.parametrize('nested', [False, True])
def test_rejects_nonfinite_values(value, nested):
    case = copy.deepcopy(EXAMPLE)
    if nested:
        case['lighting']['schedule']['weekday'][0] = value
    else:
        case['geometry']['floor_area_m2'] = value
    assert any('must be finite' in error for error in validate_scenario(case))


@pytest.mark.parametrize('season', ['heating', 'cooling'])
@pytest.mark.parametrize('period', [None, '', '   ', '1991–2020'])
def test_degree_day_reference_period(season, period):
    case = copy.deepcopy(EXAMPLE)
    case['climate'][f'{season}_degree_days_c_days'] = 1000
    case['climate'][f'{season}_degree_day_base_c'] = 18
    case['climate']['degree_day_reference_period'] = period
    assert bool(validate_scenario(case)) == (period != '1991–2020')


@pytest.mark.parametrize('start,end', [('08:00','17:00'),('22:00','06:00'),('08:00','08:00')])
def test_supported_operating_time_conventions(start, end):
    case = copy.deepcopy(EXAMPLE)
    case['operating_schedule'].update(start_time=start, end_time=end)
    assert validate_scenario(case) == []


@pytest.mark.parametrize('end', ['24:00','08:60','8:00'])
def test_invalid_operating_time(end):
    case = copy.deepcopy(EXAMPLE)
    case['operating_schedule']['end_time'] = end
    assert validate_scenario(case)
