# Canadian weather report

These Python scripts retrieve forecasts for selected Canadian cities from Open-Meteo and produce a PDF report. The fetcher uses network access; review the service's terms and privacy policy before use. Weather data is an estimate and should not be used as the sole source for safety decisions.

Requirements: Python 3, `requests`, and `reportlab`.

```bash
python -m pip install requests reportlab
python fetch_weather.py --output canada_weather.json
python generate_report_pdf.py --input canada_weather.json --output canada_weather_report.pdf
```

Use `python fetch_weather.py --help` and `python generate_report_pdf.py --help` for available options. The generated data and reports should stay out of Git if they contain private information. The network and PDF workflow has not been tested in this environment.
