# Building Scenario Data Structure

## Purpose

The Building Scenario Data Structure defines a standardized format for representing building information used by the Smart Building Energy Efficiency Simulator.

The structure separates building data from the Python calculation logic so that building scenarios can be created, modified, saved, and loaded without requiring changes to the underlying calculation functions.

JSON is used as the primary storage format because it supports nested groups of related building attributes and is human-readable and easy to process in Python.

## Structure Overview

A building scenario contains the following major sections:

- Building identification
- Geometry
- Occupancy
- Operating schedule
- Envelope and construction
- Climate and location
- Lighting
- HVAC
- Equipment

## Field Definitions

### Building Identification

| Field | Description | Unit | Example |
|---|---|---|---|
| `building_id` | Unique identifier for the building scenario | N/A | `BLDG-001` |
| `building_type` | Building use or category | N/A | `small_office` |

### Geometry

| Field | Description | Unit | Example |
|---|---|---|---|
| `geometry.floor_area_sqft` | Total conditioned floor area | ft² | `5000` |
| `geometry.building_length_ft` | Approximate building length | ft | `100` |
| `geometry.building_width_ft` | Approximate building width | ft | `50` |
| `geometry.number_of_floors` | Number of above-grade floors | count | `1` |

### Occupancy

| Field | Description | Unit | Example |
|---|---|---|---|
| `occupancy.maximum_occupants` | Maximum expected building occupancy | people | `30` |
| `occupancy.typical_occupants` | Typical occupancy during occupied periods | people | `25` |

### Operating Schedule

| Field | Description | Unit | Example |
|---|---|---|---|
| `operating_schedule.days_per_week` | Typical number of operating days per week | days/week | `5` |
| `operating_schedule.start_time` | Typical daily operating start time | HH:MM, 24-hour | `08:00` |
| `operating_schedule.end_time` | Typical daily operating end time | HH:MM, 24-hour | `17:00` |

### Envelope and Construction

| Field | Description | Unit | Example |
|---|---|---|---|
| `envelope.construction_year` | Original building construction year | year | `2010` |
| `envelope.wall_r_value` | Nominal thermal resistance of exterior wall assembly | h·ft²·°F/Btu | `13` |
| `envelope.roof_r_value` | Nominal thermal resistance of roof assembly | h·ft²·°F/Btu | `30` |
| `envelope.window_u_factor` | Window thermal transmittance | Btu/(h·ft²·°F) | `0.35` |

### Climate and Location

| Field | Description | Unit | Example |
|---|---|---|---|
| `climate.city` | City associated with the building scenario | N/A | `Indianapolis` |
| `climate.state` | State or equivalent region | N/A | `Indiana` |
| `climate.climate_zone` | Climate-zone identifier used by the simulator | N/A | `5A` |

### Lighting

| Field | Description | Unit | Example |
|---|---|---|---|
| `lighting.lighting_power_density_w_sqft` | Installed lighting power per unit floor area | W/ft² | `0.9` |
| `lighting.hours_per_day` | Typical lighting operating duration | hours/day | `9` |

### HVAC

| Field | Description | Unit | Example |
|---|---|---|---|
| `hvac.system_type` | General HVAC system classification | N/A | `packaged_rooftop` |
| `hvac.heating_setpoint_f` | Occupied heating thermostat setpoint | °F | `68` |
| `hvac.cooling_setpoint_f` | Occupied cooling thermostat setpoint | °F | `75` |

### Equipment

| Field | Description | Unit | Example |
|---|---|---|---|
| `equipment.equipment_power_density_w_sqft` | Plug and equipment power per unit floor area | W/ft² | `0.75` |
| `equipment.hours_per_day` | Typical equipment operating duration | hours/day | `9` |

## JSON Storage

Building scenarios are stored as JSON objects.

Example:

```json
{
  "building_id": "BLDG-001",
  "building_type": "small_office",
  "geometry": {
    "floor_area_sqft": 5000,
    "number_of_floors": 1
  }
}
```

The complete example is available at:

`data/building_assumptions/example_building_scenario.json`

The formal JSON Schema is available at:

`data/building_assumptions/building_scenario_schema.json`

## Scenario Independence

Calculation functions should consume values from the building scenario rather than contain scenario-specific values directly in Python code.

For example:

```python
floor_area = scenario["geometry"]["floor_area_sqft"]
lighting_power_density = scenario["lighting"]["lighting_power_density_w_sqft"]
```

This design allows a different JSON scenario to be loaded without modifying the underlying calculation logic.

## Validation

The JSON Schema defines:

- Required scenario sections
- Required fields
- Expected data types
- Basic numeric constraints
- Time formatting
- Whether additional undefined properties are permitted

Application-level validation may be added later when scenario loading and calculation functionality are implemented.

## Assumptions and Example Values

Values in `example_building_scenario.json` are illustrative examples used to demonstrate the data structure.

They should not be interpreted as approved project energy assumptions or benchmark values.

Energy-related default values and calculation assumptions should be established separately using the project's approved public reference sources and documented methodology.

## Extensibility

The structure groups related inputs into independent sections so additional fields can be introduced as simulator requirements evolve.

Future scenario attributes should be added through documented schema changes rather than by embedding building-specific assumptions directly in calculation functions.