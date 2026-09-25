# Smart Building Energy Efficiency Simulator

An open-source Python and Streamlit simulator for exploring building energy-efficiency scenarios and comparing estimated baseline and post-efficiency energy consumption.

## Project Overview

Building energy consumption is influenced by factors such as building size, occupancy, lighting, HVAC operation, insulation, and climate.

The Smart Building Energy Efficiency Simulator provides an educational and exploratory tool that allows users to modify building characteristics, apply selected efficiency measures, and understand their estimated impact on energy consumption.

The project prioritizes transparency and reproducibility. Energy assumptions and calculation methodologies will be based on publicly available reference information and clearly documented.

## Project Goals

The simulator is designed to:

- Create configurable building scenarios.
- Estimate baseline energy consumption.
- Apply energy-efficiency measures.
- Estimate post-efficiency energy consumption.
- Compare baseline and post-efficiency results.
- Display estimated energy savings.
- Document assumptions, methodologies, and public data sources.
- Provide reproducible results for identical inputs.

## Planned Efficiency Measures

Initial efficiency measures may include:

- LED lighting upgrades
- HVAC schedule adjustments
- Thermostat adjustments
- Insulation improvements
- Other supported efficiency measures based on documented public reference data

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Pytest
- JSON / CSV
- Git and GitHub

## Project Architecture

The project follows a modular architecture:

```text
smart-building-energy-efficiency-simulator/
├── app/
│   ├── calculations/       # Energy calculation logic
│   ├── models/             # Building and scenario data models
│   ├── ui/                 # Streamlit user interface
│   └── utils/              # Shared utility functions
├── data/
│   ├── building_assumptions/
│   └── efficiency_measures/
├── docs/                   # Project documentation and assumptions
├── tests/                  # Automated tests
├── CONTRIBUTING.md
├── README.md
└── requirements.txt
```

## Development Setup

Clone the repository:

```bash
git clone https://github.com/deepikachoppara2923-cloud/smart-building-energy-efficiency-simulator.git
cd smart-building-energy-efficiency-simulator
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

The Streamlit application will be added during the UI development phase.

Once available, it will be run locally using:

```bash
streamlit run app.py
```

## Testing

Run automated tests with:

```bash
pytest
```

Testing will include unit, integration, validation, and regression testing as the simulator develops.

## Development Workflow

Development follows a branch-based workflow:

```text
main
  └── develop
       ├── feature/*
       └── fix/*
```

- `main` contains stable and approved code.
- `develop` is used for ongoing integration.
- `feature/*` branches are used for new functionality.
- `fix/*` branches are used for bug fixes.

Changes should be submitted through Pull Requests for review before integration.

See `CONTRIBUTING.md` for the complete contribution workflow.

## Data Sources and Assumptions

The simulator will rely on publicly available energy reference information.

Potential sources identified in the project requirements include:

- U.S. Department of Energy (DOE)
- Commercial Buildings Energy Consumption Survey (CBECS)
- U.S. Environmental Protection Agency (EPA)
- ASHRAE reference information

Specific values, sources, assumptions, simplifications, units, and limitations will be documented as calculation methodologies are developed.

## Current Project Status

Initial repository and development workflow setup.

Planned development phases:

1. Environment setup and baseline calculation engine
2. Efficiency measure integration
3. Streamlit user interface
4. Full integration and testing
5. Validation and documentation
6. Open-source release preparation

## Contributing

Contributions should follow the workflow described in `CONTRIBUTING.md`.