from datetime import datetime
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Sum
from zoneinfo import ZoneInfo


def default_results_available_at():
    return datetime(2027, 2, 7, 18, 0, tzinfo=ZoneInfo("Africa/Douala"))


class Election(models.Model):
    name = models.CharField(max_length=160, help_text="For example: 2026 Municipal Election")
    election_date = models.DateField(null=True, blank=True)
    results_available_at = models.DateTimeField(
        default=default_results_available_at,
        help_text="Public results stay hidden until this date and time (Cameroon time).",
    )
    area = models.CharField(max_length=120, default="Bamenda I, North-West Region, Cameroon")
    is_published = models.BooleanField(default=False, help_text="Only published elections appear on the public site.")
    is_demo = models.BooleanField(default=False, help_text="Marks a fictional demonstration election and excludes its demo units from official unit counts.")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-election_date", "-created_at")

    def __str__(self):
        return self.name


class PollingUnit(models.Model):
    position = models.PositiveIntegerField(default=0, help_text="Order in the source polling-station list")
    name = models.CharField(max_length=160, unique=True)
    centre = models.CharField(max_length=160, blank=True, help_text="Optional polling centre or neighbourhood")
    registered_voters = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    is_active = models.BooleanField(default=True)
    is_demo = models.BooleanField(default=False, help_text="Fictional sample unit; excluded from the available polling-unit count.")
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ("position", "name")

    def __str__(self):
        return f"{self.name}" + (f" — {self.centre}" if self.centre else "")


class Party(models.Model):
    name = models.CharField(max_length=120, unique=True)
    abbreviation = models.CharField(max_length=24, unique=True)
    colour = models.CharField(max_length=7, default="#147D64", help_text="Hex colour, e.g. #147D64")
    logo = models.ImageField(upload_to="party_logos/", blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("name",)

    def __str__(self):
        return f"{self.abbreviation} — {self.name}"


class Candidate(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name="candidates")
    party = models.ForeignKey(Party, on_delete=models.CASCADE, related_name="candidates")
    name = models.CharField(max_length=160)
    position = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(31)],
        help_text="Order in the party list (1–31)",
    )
    photo = models.ImageField(upload_to="candidates/%Y/%m/", blank=True)

    class Meta:
        ordering = ("party__name", "position", "name")
        constraints = [
            models.UniqueConstraint(
                fields=("election", "party", "position"),
                name="unique_candidate_position_per_party_election",
            ),
        ]

    def __str__(self):
        return f"{self.name} ({self.party.abbreviation}, #{self.position})"


class UnitResult(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Awaiting results"
        PROVISIONAL = "provisional", "Provisional"
        VERIFIED = "verified", "Verified from PV"

    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name="unit_results")
    polling_unit = models.ForeignKey(PollingUnit, on_delete=models.PROTECT, related_name="results")
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    registered_voters = models.PositiveIntegerField(
        null=True,
        blank=True,
        default=None,
        help_text="Defaults to the polling unit's registered-voter count; edit only if this election's figure differs.",
    )
    ballots_cast = models.PositiveIntegerField(default=0)
    valid_votes = models.PositiveIntegerField(default=0)
    rejected_ballots = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("polling_unit__name",)
        constraints = [models.UniqueConstraint(fields=("election", "polling_unit"), name="unique_unit_result_per_election")]

    def __str__(self):
        return f"{self.election}: {self.polling_unit}"

    def save(self, *args, **kwargs):
        if self.registered_voters is None and self.polling_unit_id:
            self.registered_voters = self.polling_unit.registered_voters
        super().save(*args, **kwargs)

    @property
    def party_vote_total(self):
        return self.party_results.aggregate(total=Sum("votes"))["total"] or 0

    @property
    def turnout_percent(self):
        return round(self.ballots_cast * 100 / self.registered_voters, 1) if self.registered_voters else 0


class PartyResult(models.Model):
    unit_result = models.ForeignKey(UnitResult, on_delete=models.CASCADE, related_name="party_results")
    party = models.ForeignKey(Party, on_delete=models.PROTECT, related_name="results")
    votes = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])

    class Meta:
        ordering = ("-votes", "party__name")
        constraints = [models.UniqueConstraint(fields=("unit_result", "party"), name="unique_party_per_unit_result")]

    def __str__(self):
        return f"{self.party.abbreviation}: {self.votes}"

    @property
    def percentage(self):
        total = self.unit_result.valid_votes
        return round(self.votes * 100 / total, 1) if total else 0


class EvidencePhoto(models.Model):
    class Category(models.TextChoices):
        PV = "pv", "Procès-verbal (PV)"
        REPRESENTATIVE = "representative", "Party representative"
        OTHER = "other", "Other evidence"

    unit_result = models.ForeignKey(UnitResult, on_delete=models.CASCADE, related_name="photos")
    category = models.CharField(max_length=20, choices=Category.choices)
    image = models.ImageField(upload_to="evidence/%Y/%m/")
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("category", "uploaded_at")

    def __str__(self):
        return self.caption or self.get_category_display()
