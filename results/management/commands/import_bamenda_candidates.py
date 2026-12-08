from datetime import date, datetime
from zoneinfo import ZoneInfo

from django.core.management.base import BaseCommand

from results.models import Candidate, Election, Party


ROSTERS = {
    "RDPC": [
        "ACHOBONG TAMBENG PAUL", "MBIGHA NJAH FELIX", "MEKOM SAMUEL TALEH",
        "FUNDON PHUS KISANG", "TAMANJONG PIUS AZIWOH", "NGWAFU ANNA TANJANG",
        "ANANTOU ACHAP ABRAHAMS", "ATANGA TERENCE FORCHIE", "TANIFORM GABRIEL FRU",
        "ISA UMARU", "DZOYIN MARCELINE", "ANGAH CHRISTOPHER AKO", "KONGRAN BELTHA MOBOH",
        "MENGWI NICOLINE NFORMINIH", "ELVIS NGESS NSOM", "VIBANGSI ERIC NGANG KINDER",
        "TENE ANDRE", "NGWAMULAH PHANNEL NWAFOR", "NDI TONY BAMU", "BOBGA CHARLES BAJIA",
        "ASSENEH CHRISTINE LAMBOU", "TALA TERENCE TANUE", "NDEH MARTINA NGNUE",
        "TASI ASANA FONKAM", "TANSEH EDISON TANUE", "ASONGWE PRIDE TABIFOR",
        "TAMACHAMBI EPSE NESE YINGCHO REGINE", "EVARISTUS YONDOH ACHUFOR",
        "TEBACK GEORGE ATEH", "NDIFOR ROSELINE FUHTUNG", "KAMBI THERESIA MATOH",
    ],
    "SDF": [
        "TANTOH EMMANUEL", "ACHO JOSEPH NJI", "CELINE FRI NDANJEM", "NDIFOR RICHARD MANJONG",
        "KUTNJEM HANZA MONKAREE", "ATONGSIRI MEFOR", "ABONGWA RUBEN FONGWA",
        "ASANGANA JOSEPH GENJANG", "ANGUCHEA PETER MBUH", "CHANTAL NGUMBI ADAMU",
        "TAMANCHAMBI ELTON TANIFORM", "CHE MOS AWEKEM", "FORBUH IVOR ASAMBANG",
        "ABONGWA NORRIS NCHUTOGU", "ABONGWA ROSELINE MAFOR", "FORMBUI GEORGE MBIH",
        "JUSTINA NDOSIRI", "ABONGWA WILFRED TANIFORM", "LIMA EMMANUEL BOMA",
        "AMBE IGNATIUS NEBA", "AGHANDUM MACCLAY FRINWI", "FUNDON NTUNGFON STEPHEN",
        "RAFIATU UMARU", "KENDONG ANTHONY NJAM", "AFONGNDA LILIAN TANIFORM",
        "NDOH TONY CHE", "MBACHI PETER", "TAMBUH TANSINDA", "MBONG MARTINA",
        "AYUNUE KENNETH", "ASONGWE FABIAN ASONGWE",
    ],
    "MRC": [
        "BONGWA SONGWE ERNEST", "DJEUDOCK BASILE", "TITA LIZETTE WEIBOH",
        "TAKWI HENRY TANSINDA", "TCHIO TCHINDA CHARLES", "MUNGUH CHARLES",
        "LONTCHI TINDO CARPOWE", "FONGOH BERTRAND", "TANUE BELTUS ASANGBE",
        "HACHIA PALALU BABA", "MUNGEYI CYRIL SIGTEMGA", "AZEMAFAACK DONDJI MELANIE DORICE",
        "FORSUH NFORNGWA NEVIE TANUE", "AKWESHE ZEPHNIAH ASAH", "KUETCHE GASTON LEDOUX",
        "MAKOUTCHOUANG IRENE", "ADAMU ASSAN", "FUNDON PAUL NJEMCHE", "AYEAH FIDELIS NDITA",
        "ANYAM MULUH THEODORE", "NGWA CHOFOR ALFRED", "DINE NESTOR BONGFEN",
        "NWANA LANGMIA", "FONGU IVO MULAH", "AKOH WILFRED JORGHANA",
        "TANTOH VINCENT MABOH", "AMABOH GLORY LEMFU", "IDRISSU YAHAYA BALA",
        "NYINCHO CLARIS MOMSEGAH", "TUMMAKU DONATUS", "CALTIME ABDURAMAN",
    ],
}


class Command(BaseCommand):
    help = "Import the Bamenda I municipal candidate lists from the provided ELECAM extract."

    def handle(self, *args, **options):
        election, _ = Election.objects.update_or_create(
            name="2027 Municipal Elections",
            defaults={
                "election_date": date(2027, 2, 7),
                "results_available_at": datetime(2027, 2, 7, 18, 0, tzinfo=ZoneInfo("Africa/Douala")),
                "area": "Bamenda I, North-West Region, Cameroon",
                "is_published": True,
                "is_demo": False,
            },
        )
        # Municipal elections are the only public election this project will track.
        Election.objects.exclude(pk=election.pk).update(is_published=False)
        imported = 0
        for abbreviation, names in ROSTERS.items():
            party, _ = Party.objects.update_or_create(
                abbreviation=abbreviation,
                defaults={"name": abbreviation, "is_active": True},
            )
            for position, name in enumerate(names, start=1):
                Candidate.objects.update_or_create(
                    election=election,
                    party=party,
                    position=position,
                    defaults={"name": name},
                )
                imported += 1

        self.stdout.write(self.style.SUCCESS(
            f"Imported {imported} candidates across {len(ROSTERS)} party lists for {election}."
        ))
