# SOC L1 - Brute Force Detector

An interactive Python and Streamlit tool for SOC Tier 1 log analysis that parses Linux authentication logs (`auth.log`, `.log`, `.txt`), extracts IPv4 addresses with regular expressions, counts repeated failed attempts, and highlights potential SSH brute-force sources.

## Live Demo
https://soc-log-analyzer1-bewet2emkrjxnb9z5j3iaf.streamlit.app/

## Features
- Upload `.log` or `.txt` authentication log files (`sample.log` included for quick testing).
- Filter lines containing `Failed` or `Invalid` and extract IPv4 addresses using Regex.
- Count failed attempts with `Counter` and detect suspicious sources against a configurable threshold slider (`2`–`10`).
- Display real-time alerts, a bar chart, and a JSON breakdown in Streamlit.

## Project Structure
- `app.py` — Streamlit UI and log parsing / detection logic
- `requirements.txt` — Python dependencies
- `sample.log` — Sample Linux authentication log for testing
- `README.md` — Project documentation

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
