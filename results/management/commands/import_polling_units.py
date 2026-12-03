import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from results.models import PollingUnit


class Command(BaseCommand):
    help = "Import or update polling units from a CSV with position, station_name, location, registered_voters columns."

    def add_arguments(self, parser):
        parser.add_argument(
            "csv_path",
            nargs="?",
            default=str(Path("data") / "bamenda_i_polling_units.csv"),
            help="CSV file path (defaults to the supplied Bamenda I list).",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        csv_path = Path(options["csv_path"])
        if not csv_path.is_file():
            raise CommandError(f"CSV file not found: {csv_path}")

        created = updated = 0
        seen = set()
        try:
            with csv_path.open(encoding="utf-8-sig", newline="") as source:
                reader = csv.DictReader(source)
                required = {"position", "station_name", "location", "registered_voters"}
                if not required.issubset(reader.fieldnames or []):
                    raise CommandError("CSV must include: position, station_name, location, registered_voters")
                for line, row in enumerate(reader, start=2):
                    name = row["station_name"].strip()
                    if not name or name in seen:
                        raise CommandError(f"Line {line}: station name is blank or duplicated: {name!r}")
                    seen.add(name)
                    try:
                        position = int(row["position"])
                        voters = int(row["registered_voters"])
                        if position < 1 or voters < 0:
                            raise ValueError
                    except (TypeError, ValueError):
                        raise CommandError(f"Line {line}: position must be positive and voter count non-negative")

                    _, was_created = PollingUnit.objects.update_or_create(
                        name=name,
                        defaults={
                            "position": position,
                            "centre": row["location"].strip(),
                            "registered_voters": voters,
                            "is_active": True,
                        },
                    )
                    created += int(was_created)
                    updated += int(not was_created)
        except UnicodeDecodeError as exc:
            raise CommandError(f"Could not read CSV as UTF-8: {exc}") from exc

        count = len(seen)
        total_voters = sum(PollingUnit.objects.filter(name__in=seen).values_list("registered_voters", flat=True))
        self.stdout.write(self.style.SUCCESS(
            f"Imported {count} rows ({created} created, {updated} updated); "
            f"registered-voter total for this file: {total_voters:,}."
        ))
