# Bamenda I Election Results Tracker

A Django starter application for manually publishing polling-unit election results in Bamenda I, Cameroon. Polling units, parties, election cycles, results, and evidence photos are administered through Django Admin. The public site is read-only.

## Features

- Add any number of polling units and parties; there is no hard-coded list of 50.
- Record unit totals and one vote count per party for each election.
- Automatically calculate party shares from valid votes and turnout from registered voters.
- Attach multiple procès-verbal (PV), representative, and other evidence images to each unit result.
- Mark each unit's result as awaiting, provisional, or verified from PV.
- Publish elections when ready; unpublished elections stay hidden from the public site.
- Show the 31-candidate municipal lists for RDPC, SDF, and MRC on the landing page, with party tabs and optional candidate photos.

## Run locally

The project uses SQLite by default (`db.sqlite3` in the project folder). Django does not create application tables until migrations are applied. From the project folder, run:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py import_polling_units
python manage.py import_bamenda_candidates
python manage.py createsuperuser
python manage.py runserver
```

Then visit `http://127.0.0.1:8000/` or `/admin/`. On Windows, `setup_local.ps1` runs dependency installation, migrations, the polling-unit import, and the development server for you. The supplied `data/bamenda_i_polling_units.csv` contains 49 stations and 14,784 registered voters transcribed from the user's provided list. These are previous-election figures and should be confirmed against the current official list before use for an upcoming election. The import command is safe to rerun: it updates matching station names and counts without deleting other polling units. For a throwaway interface preview only, `python manage.py seed_demo` adds explicitly fictional `DEMO ONLY` records; remove those with `python manage.py clear_demo`.

The candidate import creates or updates the published 2027 Municipal Elections record and its 93 candidate names. It hides other elections from the public site but keeps their records. In Admin, upload candidate photos and manage the municipal election's polling-unit results. Add party rows and PV or representative evidence photos inside each result form.

When an admin selects a polling unit for a new Unit Result, its registered-voter count is copied into the election-specific result. The count can be edited if that election's voter register differs from the baseline Polling Unit figure.

Each Election has a `Results available at` date and time in Django Admin. The public election page shows the countdown and hides results until that time; after it passes, the results page is shown. New elections default to February 7, 2027 at 6:00 PM Cameroon time, and an admin can change the release time for a different election. The same release gate applies to demo elections; set a demo election's release time in the past when you need to preview its results page.

## Production notes

Set a strong `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, and `DJANGO_ALLOWED_HOSTS` before deployment. Use PostgreSQL and durable private object storage or a protected media host in production; Django's development media serving is enabled only while `DEBUG` is on. Configure HTTPS, backups, image-size limits, and a review procedure for verification status. Treat uploaded photos as public evidence only if consent and safety have been considered. This tracker displays manually entered figures; it is not an official certified results authority.

## Terminology

The interface uses “polling unit” for a voting location. “PV” is expanded as *procès-verbal* (signed results record). Adjust the wording if the election authority or the community uses a different official label for the particular election.
