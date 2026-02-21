# Hybrid AI Decision Support System for Renewable Energy

This project recommends the most suitable renewable energy source (Solar, Wind, Hydro, Biomass) for a geographic region.

## How it works

1. NASA satellite climate data → Machine Learning prediction
2. Environmental description → Context reasoning
3. Fusion → Final recommendation

## Run Locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Example

Input: Mumbai (coastal region)
Output: Wind Energy

## Technologies

* Machine Learning (Random Forest)
* Decision Support System
* NASA POWER Dataset
* Streamlit Web App
