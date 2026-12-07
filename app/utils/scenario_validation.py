"""Input-only JSON Schema and cross-field validation. No energy calculations."""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA_PATH = Path(__file__).resolve().parents[2] / 'data' / 'building_assumptions' / 'building_scenario_schema.json'
MIN_SETPOINT_GAP_C = 1.5  # Provisional reviewer-suggested validation threshold


def _nonfinite_errors(value, path='root'):
    if isinstance(value, float) and not math.isfinite(value):
        yield f'{path}: numeric value must be finite'
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from _nonfinite_errors(item, f'{path}.{key}')
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from _nonfinite_errors(item, f'{path}.{index}')


def _reject_constant(value):
    raise ValueError(f'Non-standard JSON numeric constant: {value}')


def validate_scenario(scenario: dict, schema: dict | None = None) -> list[str]:
    """Return readable validation errors; empty list means valid input structure."""
    finite_errors = list(_nonfinite_errors(scenario))
    if finite_errors:
        return sorted(finite_errors)
    if schema is None:
        schema = json.loads(SCHEMA_PATH.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    errors = [f"{'.'.join(map(str, err.absolute_path)) or 'root'}: {err.message}"
              for err in Draft202012Validator(schema).iter_errors(scenario)]
    if not isinstance(scenario, dict):
        return sorted(errors)
    hvac = scenario.get('hvac')
    if isinstance(hvac, dict):
        for heating_key, cooling_key in (
            ('heating_setpoint_c', 'cooling_setpoint_c'),
            ('unoccupied_heating_setpoint_c', 'unoccupied_cooling_setpoint_c'),
        ):
            h, c = hvac.get(heating_key), hvac.get(cooling_key)
            if (isinstance(h, (int, float)) and not isinstance(h, bool)
                    and isinstance(c, (int, float)) and not isinstance(c, bool)
                    and c - h < MIN_SETPOINT_GAP_C - 1e-9):
                errors.append(f'hvac.{cooling_key}: must be at least {MIN_SETPOINT_GAP_C} °C above {heating_key}')
    occ = scenario.get('occupancy')
    if isinstance(occ, dict):
        typical, maximum = occ.get('typical_occupants'), occ.get('maximum_occupants')
        if (Draft202012Validator.TYPE_CHECKER.is_type(typical, "integer")
                and Draft202012Validator.TYPE_CHECKER.is_type(maximum, "integer")
                and typical > maximum):
            errors.append('occupancy.typical_occupants: cannot exceed maximum_occupants')
    climate = scenario.get('climate')
    if isinstance(climate, dict):
        for season in ('heating', 'cooling'):
            if (climate.get(f'{season}_degree_days_c_days') is not None
                    and climate.get(f'{season}_degree_day_base_c') is None):
                errors.append(f'climate.{season}_degree_day_base_c: required when degree days are provided')
    envelope = scenario.get('envelope')
    if isinstance(envelope, dict) and envelope.get('infiltration_rate_ach') is not None and envelope.get('infiltration_basis') is None:
        errors.append('envelope.infiltration_basis: required when infiltration_rate_ach is provided')
    lighting = scenario.get('lighting')
    if isinstance(lighting, dict):
        controls = lighting.get('controls')
        if isinstance(controls, list) and 'none' in controls and len(controls) > 1:
            errors.append('lighting.controls: none cannot be combined with other controls')
    return sorted(errors)


def main() -> int:
    if len(sys.argv) != 2:
        print('Usage: python app/utils/scenario_validation.py PATH_TO_SCENARIO_JSON', file=sys.stderr)
        return 2
    try:
        scenario = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'),
                              parse_constant=_reject_constant)
    except (OSError, ValueError) as exc:
        print(f'INVALID: {exc}', file=sys.stderr)
        return 1
    errors = validate_scenario(scenario)
    if errors:
        for error in errors:
            print(f'INVALID: {error}', file=sys.stderr)
        return 1
    print('Scenario is valid (JSON Schema and cross-field checks).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
