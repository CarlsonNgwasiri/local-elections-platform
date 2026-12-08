$ErrorActionPreference = 'Stop'

python -m pip install -r requirements.txt
python manage.py migrate
python manage.py import_polling_units
python manage.py import_bamenda_candidates
python manage.py runserver
