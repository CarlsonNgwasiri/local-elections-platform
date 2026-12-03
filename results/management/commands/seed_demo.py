from datetime import date

from django.core.management.base import BaseCommand

from results.models import Election, Party, PartyResult, PollingUnit, UnitResult


class Command(BaseCommand):
    help = "Create clearly labeled fictional sample data for a local demo."

    def handle(self, *args, **options):
        election, _ = Election.objects.update_or_create(
            name="DEMO ONLY — Sample Local Election",
            defaults={
                "election_date": date(2026, 10, 1),
                "area": "DEMO ONLY — Bamenda I, Cameroon",
                "is_published": True,
                "is_demo": True,
            },
        )
        parties = []
        for abbreviation, name, colour in [
            ("SAMPLE-A", "Sample Party A (fictional)", "#147D64"),
            ("SAMPLE-B", "Sample Party B (fictional)", "#D18A25"),
            ("SAMPLE-C", "Sample Party C (fictional)", "#5267A8"),
        ]:
            party, _ = Party.objects.update_or_create(
                abbreviation=abbreviation,
                defaults={"name": name, "colour": colour, "is_active": True},
            )
            parties.append(party)

        examples = [
            ("DEMO UNIT 01", "Sample Centre North", 200, 150, [75, 45, 25], 5),
            ("DEMO UNIT 02", "Sample Centre Central", 180, 132, [60, 45, 23], 4),
            ("DEMO UNIT 03", "Sample Centre South", 210, 160, [80, 50, 23], 7),
            ("DEMO UNIT 04", "Sample Centre East", 175, 120, [47, 44, 25], 4),
            ("DEMO UNIT 05", "Sample Centre West", 190, 141, [65, 42, 30], 4),
        ]
        for name, centre, registered, cast, votes, rejected in examples:
            unit, _ = PollingUnit.objects.update_or_create(
                name=name,
                defaults={"centre": centre, "registered_voters": registered, "is_active": True, "is_demo": True},
            )
            result, _ = UnitResult.objects.update_or_create(
                election=election,
                polling_unit=unit,
                defaults={
                    "status": UnitResult.Status.PROVISIONAL,
                    "registered_voters": registered,
                    "ballots_cast": cast,
                    "valid_votes": sum(votes),
                    "rejected_ballots": rejected,
                },
            )
            for party, count in zip(parties, votes):
                PartyResult.objects.update_or_create(
                    unit_result=result,
                    party=party,
                    defaults={"votes": count},
                )

        self.stdout.write(self.style.SUCCESS(
            "Added fictional DEMO ONLY election data. Remove it with: "
            "python manage.py clear_demo"
        ))
