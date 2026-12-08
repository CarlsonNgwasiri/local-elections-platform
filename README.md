# Bamenda I Election Results Tracker

A Django website for publishing manually entered election results for Bamenda I Subdivision, Cameroon. Administrators manage elections, polling units, parties, unit results, and supporting result documents through Django Admin. Visitors can follow each election, see progress across known polling units, compare party totals, and inspect individual unit results and evidence.

## Features

<<<<<<< HEAD
- Add any number of polling units and parties; there is no hard-coded list of 50.
- Record unit totals and one vote count per party for each election.
- Automatically calculate party shares from valid votes and turnout from registered voters.
- Attach multiple procès-verbal (PV), representative, and other evidence images to each unit result.
- Mark each unit's result as awaiting, provisional, or verified from PV.
- Publish elections when ready; unpublished elections stay hidden from the public site.
- Show the 31-candidate municipal lists for RDPC, SDF, and MRC on the landing page, with party tabs and optional candidate photos.
=======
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
>>>>>>> b45b7013fbb3b7e61bcd2d56011fcb4c83a77ce6

## Run locally

1. Install Python 3.13 or a compatible Python version and create a virtual environment.
2. Install the packages:

<<<<<<< HEAD
```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py import_polling_units
python manage.py import_bamenda_candidates
python manage.py createsuperuser
python manage.py runserver
```
=======
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
>>>>>>> b45b7013fbb3b7e61bcd2d56011fcb4c83a77ce6

3. Apply database migrations and create an administrator:

<<<<<<< HEAD
The candidate import creates or updates the published 2027 Municipal Elections record and its 93 candidate names. It hides other elections from the public site but keeps their records. In Admin, upload candidate photos and manage the municipal election's polling-unit results. Add party rows and PV or representative evidence photos inside each result form.
=======
   ```powershell
   python manage.py migrate
   python manage.py createsuperuser
   ```
>>>>>>> b45b7013fbb3b7e61bcd2d56011fcb4c83a77ce6

4. Start the development server:

   ```powershell
   python manage.py runserver
   ```

5. Visit `http://127.0.0.1:8000/`. Use `/admin/` to enter or update election data.

The repository also includes `setup_local.ps1` for local setup on Windows. Back up the SQLite database and uploaded media separately before deploying or changing environments. Do not use Django's development server as a public production server.
