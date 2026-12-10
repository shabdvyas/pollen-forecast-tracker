# Pollen Forecast Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Check tree, grass and weed pollen levels for Indian cities by season.

## Features

- Sample pollen data for Delhi, Mumbai, Bengaluru and Jaipur
- Standard low / moderate / high / very high scale
- Per-type levels plus the worst pollen highlighted
- Practical allergy advice for each level
- Built-in demo for Delhi spring and Mumbai summer

## How to Run

```bash
python3 pollen_forecast_tracker.py
```

Try the built-in demo (no input needed):

```bash
python3 pollen_forecast_tracker.py --demo
```

## Example Output

```
Pollen forecast - Delhi, Spring
Type         Grains/m3         Level
------------------------------------
Tree               320     Very High
Grass              180          High
Weed                60      Moderate
------------------------------------
Highest: Tree pollen. Stay indoors if possible; take allergy medicine as advised by your doctor.
```

## Author

**Shabd Vyas** — Junior AI Engineer

- Portfolio: [shabdvyas.in](https://shabdvyas.in)
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
