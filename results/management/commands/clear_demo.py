from django.core.management.base import BaseCommand

from results.models import Election, Party, PollingUnit


class Command(BaseCommand):
    help = "Remove the clearly labeled fictional sample data created by seed_demo."

    def handle(self, *args, **options):
        Election.objects.filter(name="DEMO ONLY — Sample Local Election").delete()
        PollingUnit.objects.filter(name__startswith="DEMO UNIT ").delete()
        Party.objects.filter(abbreviation__startswith="SAMPLE-").delete()
        self.stdout.write(self.style.SUCCESS("Fictional demo records removed."))
