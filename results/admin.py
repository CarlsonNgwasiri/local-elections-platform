from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, reverse
from .models import Candidate, Election, EvidencePhoto, Party, PartyResult, PollingUnit, UnitResult


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ("position", "name", "party", "election", "has_photo")
    list_filter = ("election", "party")
    search_fields = ("name", "party__name", "party__abbreviation", "election__name")
    ordering = ("election", "party", "position")
    autocomplete_fields = ("election", "party")

    @admin.display(boolean=True, description="Photo")
    def has_photo(self, candidate):
        return bool(candidate.photo)


class PartyResultInline(admin.TabularInline):
    model = PartyResult
    extra = 1
    autocomplete_fields = ("party",)


class EvidencePhotoInline(admin.StackedInline):
    model = EvidencePhoto
    extra = 0
    fields = ("category", "image", "caption")


@admin.register(UnitResult)
class UnitResultAdmin(admin.ModelAdmin):
    list_display = ("polling_unit", "election", "status", "valid_votes", "ballots_cast", "last_updated")
    list_filter = ("election", "status")
    search_fields = ("polling_unit__name", "polling_unit__centre", "election__name")
    autocomplete_fields = ("polling_unit", "election")
    inlines = (PartyResultInline, EvidencePhotoInline)
    list_select_related = ("polling_unit", "election")

    class Media:
        js = ("admin/js/unit-result-voters.js",)

    def get_urls(self):
        custom_urls = [
            path(
                "polling-unit-voters/<int:unit_id>/",
                self.admin_site.admin_view(self.polling_unit_voters),
                name="results_unitresult_polling_unit_voters",
            ),
        ]
        return custom_urls + super().get_urls()

    def polling_unit_voters(self, request, unit_id):
        from django.shortcuts import get_object_or_404

        unit = get_object_or_404(PollingUnit, pk=unit_id)
        return JsonResponse({"registered_voters": unit.registered_voters})

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        formfield = super().formfield_for_dbfield(db_field, request, **kwargs)
        if db_field.name == "registered_voters" and formfield:
            formfield.widget.attrs["data-unit-voter-url"] = reverse(
                "admin:results_unitresult_polling_unit_voters", args=[0]
            )
        return formfield


@admin.register(PollingUnit)
class PollingUnitAdmin(admin.ModelAdmin):
    list_display = ("position", "name", "centre", "registered_voters", "is_active", "is_demo")
    list_filter = ("is_active", "is_demo", "centre")
    search_fields = ("name", "centre")


@admin.register(Party)
class PartyAdmin(admin.ModelAdmin):
    list_display = ("name", "abbreviation", "colour", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "abbreviation")
    ordering = ("name",)


@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ("name", "election_date", "results_available_at", "area", "is_published", "is_demo")
    list_filter = ("is_published", "is_demo", "election_date")
    search_fields = ("name", "area")


admin.site.register(EvidencePhoto)
admin.site.site_header = "Bamenda I Election Results Administration"
admin.site.site_title = "Election Results Admin"
admin.site.index_title = "Manage polling units, parties, results and evidence"
