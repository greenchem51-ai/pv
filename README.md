# PV Efficiency vs Roof Surface Temperature & Albedo

This repository contains a Python model that estimates **photovoltaic (PV) panel efficiency**
as a function of **roof surface temperature** and **roof albedo (SRI)**. 

It compares **black roofs vs cool reflective roofs**, for both **monofacial** and **bifacial PV panels**.

### Features
- Models efficiency loss due to panel heating (`temp_coeff` ~ -0.3 to -0.5 %/°C).
- Accounts for albedo-driven reflection benefits (especially for bifacial panels).
- Provides a single script (`pv_model.py`) that runs directly.
- Generates plots and CSV outputs for analysis.

### Example Result
For a **black roof (78°C)** vs **cool roof (48°C)**:
- Monofacial panel: ~**+16% relative efficiency** improvement
- Bifacial panel: ~**+31% relative efficiency** improvement

### Usage
```bash
git clone https://github.com/your-username/pv-roof-efficiency-model.git
cd pv-roof-efficiency-model
pip install -r requirements.txt
python pv_model.py
```

### License
MIT
