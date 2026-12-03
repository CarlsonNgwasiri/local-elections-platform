# Bamenda I Election Results Tracker

A Django website for publishing manually entered election results for Bamenda I Subdivision, Cameroon. Administrators manage elections, polling units, parties, unit results, and supporting result documents through Django Admin. Visitors can follow each election, see progress across known polling units, compare party totals, and inspect individual unit results and evidence.

## Features

- Add elections, polling units, and parties without a hard-coded unit or party limit.
- Record results separately for each election and polling unit.
- Summarize party vote totals and vote shares across reported units.
- Track the number of units reported against the election's known unit count.
- Store turnout figures and show polling-unit registered-voter counts.
- Attach PV and representative images and mark results as awaiting, provisional, or verified from a PV.
- Keep unpublished elections hidden from the public results pages.
- Show a results-availability countdown before the configured release time.

## Built with

- Python and Django
- HTML5, CSS, and JavaScript
- SQLite for local development

## Run locally

1. Install Python 3.13 or a compatible Python version and create a virtual environment.
2. Install the packages:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Apply database migrations and create an administrator:

   ```powershell
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Start the development server:

   ```powershell
   python manage.py runserver
   ```

5. Visit `http://127.0.0.1:8000/`. Use `/admin/` to enter or update election data.

The repository also includes `setup_local.ps1` for local setup on Windows. Back up the SQLite database and uploaded media separately before deploying or changing environments. Do not use Django's development server as a public production server.
