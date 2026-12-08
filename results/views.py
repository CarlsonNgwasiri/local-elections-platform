from django.db.models import Sum
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from .models import Candidate, Election, PartyResult, PollingUnit, UnitResult


def election_list(request):
    elections = Election.objects.filter(is_published=True)
    return render(request, "results/election_list.html", {"elections": elections})


def candidate_lists_for(election):
    candidates = Candidate.objects.filter(election=election).select_related("party")
    grouped = {}
    for candidate in candidates:
        grouped.setdefault(candidate.party_id, {"party": candidate.party, "candidates": []})["candidates"].append(candidate)
    return list(grouped.values())


def election_detail(request, pk):
    election = get_object_or_404(Election, pk=pk, is_published=True)
    polling_units = PollingUnit.objects.filter(is_active=True, is_demo=False)
    if timezone.now() < election.results_available_at:
        release_at = timezone.localtime(election.results_available_at)
        return render(request, "results/election_countdown.html", {
            "election": election,
            "candidate_lists": candidate_lists_for(election),
            "polling_units": polling_units,
            "polling_unit_count": polling_units.count(),
            "countdown_date": release_at,
            "countdown_datetime": release_at.isoformat(),
            "countdown_heading": "Countdown to results day",
            "countdown_title": election.name,
        })

    results = election.unit_results.filter(
        polling_unit__is_demo=election.is_demo,
    ).select_related("polling_unit").prefetch_related("party_results__party", "photos")
    reported_results = results.exclude(status=UnitResult.Status.PENDING)
    totals = reported_results.aggregate(votes=Sum("valid_votes"), ballots=Sum("ballots_cast"))
    totals["units"] = PollingUnit.objects.filter(is_active=True, is_demo=False).count()
    totals["reported"] = results.exclude(status=UnitResult.Status.PENDING).count()
    totals["reported_percent"] = round(totals["reported"] * 100 / totals["units"]) if totals["units"] else 0
    totals["votes"] = totals["votes"] or 0
    totals["ballots"] = totals["ballots"] or 0

    party_results = list(
        PartyResult.objects.filter(
            unit_result__election=election,
            unit_result__status__in=(UnitResult.Status.PROVISIONAL, UnitResult.Status.VERIFIED),
            unit_result__polling_unit__is_demo=election.is_demo,
        )
        .values("party__name", "party__abbreviation", "party__colour")
        .annotate(votes=Sum("votes"))
        .order_by("-votes", "party__name")
    )
    for party in party_results:
        party["percentage"] = round(party["votes"] * 100 / totals["votes"], 1) if totals["votes"] else 0

    return render(request, "results/election_detail.html", {
        "election": election,
        "polling_units": polling_units,
        "polling_unit_count": polling_units.count(),
        "results": results,
        "totals": totals,
        "party_results": party_results,
    })


def unit_detail(request, election_pk, unit_pk):
    election = get_object_or_404(Election, pk=election_pk, is_published=True)
    result = get_object_or_404(
        UnitResult.objects.select_related("polling_unit", "election").prefetch_related("party_results__party", "photos"),
        election=election, polling_unit_id=unit_pk,
    )
    return render(request, "results/unit_detail.html", {"election": election, "result": result})
