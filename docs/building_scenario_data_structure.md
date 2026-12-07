# Building Scenario Data Structure (Task 2 – Review Revision)

## Purpose and status

This document defines the **input data contract** for the Smart Building Energy Efficiency Simulator. Building scenarios are stored as JSON, separate from Python calculations. The revision responds to the HVAC, lighting and equipment review comments dated 12, 14 and 16 November 2026.

**Technical-review boundary:** No energy model, HVAC calculation, capacity autosizing, ventilation rate selection, or efficiency conversion has been implemented or approved here. Example values illustrate input format; they are **not approved design assumptions or recommended defaults**. Fields set to `null` are intentionally unknown/pending engineering review and must not silently be interpreted as zero.

## Structure overview

The top-level sections remain: building identification, geometry, occupancy, operating schedule, envelope, climate, lighting, HVAC, and equipment. The schema uses JSON Schema Draft 2020-12 and rejects undefined fields.

## Field definitions

### Building identification

| Field | Description | Unit | Example |
|---|---|---|---|
| `building_id` | Unique scenario identifier | — | `BLDG-001` |
| `building_type` | Building use classification: `small_office`, `single_family_residential`, `stand_alone_retail` | — | `small_office` |

### Geometry

| Field | Description | Unit | Example |
|---|---|---|---|
| `geometry.floor_area_m2` | Total conditioned floor area | m² | `464.52` |
| `geometry.building_length_m` | Approximate length (optional) | m | `30.48` |
| `geometry.building_width_m` | Approximate width (optional) | m | `15.24` |
| `geometry.number_of_floors` | Above-grade floors | count | `1` |
| `geometry.number_of_bedrooms` | Required for residential only | count | omitted |

### Occupancy

| Field | Description | Unit | Example |
|---|---|---|---|
| `occupancy.maximum_occupants` | Maximum expected occupancy | persons | `30` |
| `occupancy.typical_occupants` | Typical occupied-period occupancy | persons | `25` |
| `occupancy.heat_gain_w_per_person` | Total heat gain per person; assumption pending review | W/person | `null` |

### Operating schedule

| Field | Description | Unit | Example |
|---|---|---|---|
| `operating_schedule.days_per_week` | Operating days | days/week | `5` |
| `operating_schedule.start_time` | Start time, local 24-hour clock | HH:MM | `08:00` |
| `operating_schedule.end_time` | End time, local 24-hour clock | HH:MM | `17:00` |

**Operating time convention (proposed for review):** An end time later than the start time denotes same-day operation; an earlier end time denotes overnight operation ending the next day. Equal start and end times denote 24-hour operation on each operating day, not zero hours. `days_per_week` counts operating days by their start day. These conventions do not generate hourly profiles or resolve holiday/daylight-saving behavior.

### Envelope and construction

| Field | Description | Unit | Example |
|---|---|---|---|
| `envelope.construction_year` | Year built | year | `2010` |
| `envelope.wall_r_value_m2k_w` | Wall assembly thermal resistance | m²·K/W | `2.289` |
| `envelope.roof_r_value_m2k_w` | Roof assembly thermal resistance | m²·K/W | `5.283` |
| `envelope.window_u_value_w_m2k` | Window thermal transmittance | W/(m²·K) | `1.987` |
| `envelope.infiltration_rate_ach` | Infiltration rate, optional | air changes/hour | `null` |
| `envelope.infiltration_basis` | `natural`, `ach50`, `other` (optional); basis matters | — | `null` |
| `envelope.window_area_m2` | Total window area, optional | m² | `null` |
| `envelope.window_to_wall_ratio` | Window area / gross exterior wall area, optional | 0–1 | `null` |

**Note:** Natural air changes/hour and ACH50 are not equivalent. Window area and window-to-wall ratio are alternative ways to describe glazing; neither is assumed from the other in this task.

### Climate and location

| Field | Description | Unit | Example |
|---|---|---|---|
| `climate.city` | City | — | `Indianapolis` |
| `climate.state` | State/province, optional outside US | — | `Indiana` |
| `climate.country` | ISO 3166-1 alpha-2 country code | — | `US` |
| `climate.latitude` | Latitude, north positive | decimal degrees | `39.7684` |
| `climate.longitude` | Longitude, east positive | decimal degrees | `-86.1581` |
| `climate.climate_zone` | Climate zone designation; scheme to be documented | — | `5A` |
| `climate.weather_file_path` | Optional local weather file | path | `null` |
| `climate.heating_degree_days_c_days` | Heating degree days | °C·day | `null` |
| `climate.heating_degree_day_base_c` | Heating degree-day base temperature | °C | `null` |
| `climate.cooling_degree_days_c_days` | Cooling degree days | °C·day | `null` |
| `climate.cooling_degree_day_base_c` | Cooling degree-day base temperature | °C | `null` |
| `climate.degree_day_reference_period` | Shared weather/reference period (e.g. 1991–2020 or 2025); nonblank text required when either degree-day value is supplied | — | `null` |

Degree-day values require a specified base temperature and weather/reference period. Both values, when supplied, must refer to the same period; the period is descriptive text, not a verified weather dataset. Weather file formats, source hierarchy, and climate-zone definitions await methodology review.

### Lighting and hourly schedules

| Field | Description | Unit | Example |
|---|---|---|---|
| `lighting.lighting_power_density_w_m2` | Connected installed power, not actual operating power | W/m² | `8.611` |
| `lighting.schedule` | Hourly schedule object | fractions | see example JSON |
| `lighting.technology` | `led`, `fluorescent`, `incandescent`, `halogen`, `mixed`, `other`, or unknown (`null`) | — | `null` |
| `lighting.controls` | List of `none`, `occupancy_sensor`, `daylight_dimming`, `time_schedule`, `manual`, `other`; `none` must stand alone | — | `["none"]` |

Each schedule has four required arrays: `weekday`, `saturday`, `sunday`, `holiday`. Each has exactly 24 numbers from 0 to 1, indexed by local hour 00–23. Holidays override the ordinary day type; the calendar source and daylight-saving handling remain to be approved. Sunday and holiday may share identical values but are stored separately. Lighting fractions represent operating fractions of connected power; equipment fractions represent active-state fractions, with load factor separate. The example weekday profile is 08:00–17:00, other days zero, purely illustrative. Do not infer approved schedules from the building operating schedule.

### HVAC

| Field | Description | Unit | Example |
|---|---|---|---|
| `hvac.system_type` | Controlled system classification | — | `packaged_rooftop_gas_furnace` |
| `hvac.system_description` | Optional detail, especially for `other` | — | omitted |
| `hvac.heating_setpoint_c` | Occupied heating setpoint, 15–25 °C | °C | `20` |
| `hvac.cooling_setpoint_c` | Occupied cooling setpoint, 20–30 °C | °C | `24` |
| `hvac.unoccupied_heating_setpoint_c` | Unoccupied heating setpoint | °C | `null` |
| `hvac.unoccupied_cooling_setpoint_c` | Unoccupied cooling setpoint | °C | `null` |
| `hvac.heating_fuel` | Heating fuel/source, controlled values | — | `natural_gas` |
| `hvac.heating_efficiency` | Optional object `{metric, value}` or `null` | fraction for AFUE/thermal efficiency; dimensionless for COP | `null` |
| `hvac.cooling_efficiency_cop` | Optional cooling COP | dimensionless | `null` |
| `hvac.ventilation.outdoor_air_l_s_per_person` | Outdoor air per occupant | L/s/person | `null` |
| `hvac.ventilation.outdoor_air_l_s_per_m2` | Outdoor air per floor area | L/s/m² | `null` |
| `hvac.ventilation.economizer_present` | Economizer availability | boolean | `null` |
| `hvac.ventilation.energy_recovery_present` | Energy recovery availability | boolean | `null` |
| `hvac.fan.fan_power_w` | Fan electrical power | W | `null` |
| `hvac.fan.fan_control` | `constant`, `variable`, `other` | — | `null` |
| `hvac.capacity.sizing_mode` | `specified`, `autosize`, `unknown` | — | `unknown` |
| `hvac.capacity.heating_capacity_kw` | Nominal heating capacity | kW | `null` |
| `hvac.capacity.cooling_capacity_kw` | Nominal cooling capacity | kW | `null` |

Allowed `system_type` values: `packaged_rooftop_gas_furnace`, `split_ac_gas_furnace`, `air_source_heat_pump`, `ptac`, `vav_chiller_boiler`, `electric_baseboard`, `other`.

Allowed `heating_fuel` values: `natural_gas`, `electricity`, `fuel_oil`, `propane`, `district_heat`, `other`, `none` (or `null` while unknown). Heating efficiency metrics are `afue`, `thermal_efficiency`, and `cop`; AFUE and thermal efficiency are fractions between 0 and 1, whereas COP is dimensionless and positive. `sizing_mode: autosize` only records an intention; **no autosizing algorithm exists in this revision**. When `sizing_mode: specified`, at least one of the heating or cooling capacities must be numeric (heating-only and cooling-only systems are permitted).

**Ventilation note:** Outdoor-air rates are input placeholders, not automatically populated ASHRAE 62.1 requirements. Applicable occupancy categories, edition, and methods require technical approval. SEER2/EER2 conversion is likewise deferred.

### Equipment

`equipment.method` selects exactly one whole-building representation; alternatives cannot coexist in a scenario.

| Method / field | Meaning | Unit |
|---|---|---|
| `power_density` | Aggregate connected equipment power | — |
| `equipment_power_density_w_m2` | Connected active power density | W/m² |
| `standby_power_density_w_m2` | Non-operating standby density; null if unknown | W/m² |
| `load_factor` | Active-state fraction of connected power; null if unknown | 0–1 |
| `schedule` | Four 24-hour profiles | fractions |
| `quantity_based` | Individual equipment categories in `items` | — |
| `items[].category` | Equipment category | — |
| `items[].quantity` | Number of units | count |
| `items[].connected_power_w_per_unit` | Connected active power per unit | W |
| `items[].standby_power_w_per_unit` | Non-operating standby per unit; null if unknown | W |
| `items[].load_factor` | Active-state fraction of connected power | 0–1 |
| `items[].schedule` | Four 24-hour profiles | fractions |
| `annual_appliances` | Residential-only annual category energy in `appliances` | — |
| `appliances[].category` | e.g. refrigerator, cooking, TV, laundry | — |
| `appliances[].annual_energy_kwh` | Annual category energy inclusive of standby | kWh/year |
| `appliances[].schedule` | Four 24-hour profiles for future allocation | fractions |

Connected power is rated installed active power; operating power is not a second additive input. For power-based methods, schedule and load factor have distinct meanings: active-state fraction and active-state loading, respectively. Future calculations must account for standby in all non-operating hours (including weekends and holidays), without counting standby again in active power or annual appliance totals. Annual appliance energy is already inclusive of standby under this proposed input convention; the allocation and baseline conventions must be confirmed against the engineering documents. No standby, hourly energy, or heat-gain formulas are implemented here. Unknown values are not zero. Method exclusivity prevents aggregate and individual equipment inputs from being added together. Mixed-method buildings would require a separately reviewed partitioning design.

## SI conversion notes (example only)

The original illustrative scenario used US customary units. The revised example uses these unit conversions, rounded for readability:

- `5000 ft² × 0.09290304 = 464.5152 m²` → `464.52 m²`.
- `100 ft × 0.3048 = 30.48 m`; `50 ft × 0.3048 = 15.24 m`.
- `R-13 × 0.1761101838 ≈ 2.289 m²·K/W`; `R-30 ≈ 5.283 m²·K/W`.
- `U-0.35 × 5.678263 ≈ 1.987 W/(m²·K)`.
- Reviewer-reported revised office LPD: `0.80 W/ft² × 10.7639104 ≈ 8.611 W/m²`; original equipment example `0.75 W/ft² ≈ 8.073 W/m²`. The lighting baseline document was not available for independent verification; this is a reviewer-reported illustrative value pending confirmation.
- `68 °F = 20 °C`; `75 °F ≈ 23.89 °C`, shown as `24 °C`.

Conversions are unit transformations of existing example values, **not an endorsement of their engineering suitability**. The example HVAC subtype is illustrative and more specific than the earlier generic `packaged_rooftop` label.

## Validation

- `data/building_assumptions/building_scenario_schema.json` defines required sections, numeric ranges, enumerations, nullable unknowns, time formatting, and rejects undefined fields.
- `app/utils/scenario_validation.py` performs JSON Schema validation **and cross-field checks**: cooling occupied setpoint must be at least **1.5 °C above** heating occupied setpoint; unoccupied cooling must exceed unoccupied heating by at least 1.5 °C when both are provided; typical occupancy cannot exceed maximum occupancy; degree days require their corresponding base temperatures; and infiltration requires its measurement basis.
- The 1.5 °C separation is a **provisional validation threshold** based on reviewer feedback, not a finalized HVAC control strategy. It can be adjusted after technical approval. JSON Schema alone cannot compare two numeric properties.
- `tests/test_building_scenario_validation.py` checks the example and invalid cases. The validator requires the Python package `jsonschema` (install with `python -m pip install jsonschema`).

Run from the repository root:

```bash
python -m pip install jsonschema pytest
python app/utils/scenario_validation.py data/building_assumptions/example_building_scenario.json
python -m pytest tests/test_building_scenario_validation.py -q
```

The schema also checks building type, residential bedroom count, hourly array length and range, holiday presence, equipment method exclusivity, and nonnegative standby and load-factor bounds. The Python validator rejects contradictory lighting controls and non-finite numeric values throughout the input. Whole-valued floating-point occupancy counts are checked consistently with integers. The schema requires a nonblank reference period when either degree-day value is supplied.

## Scenario independence and future work

Calculation functions should read values from the scenario instead of embedding building-specific numbers in code. Schema changes should be documented and reviewed. HVAC energy formulas, load methods, efficiency conversions, default assumptions, and autosizing remain out of scope pending technical review. Lighting/equipment baseline documents, actual hourly profiles, standby conventions, and calculation methodology still require technical confirmation.
