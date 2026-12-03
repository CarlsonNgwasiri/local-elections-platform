# Bamenda I Election Results Tracker

A Django starter application for manually publishing polling-unit election results in Bamenda I, Cameroon. Polling units, parties, election cycles, results, and evidence photos are administered through Django Admin. The public site is read-only.

## Features

- Add any number of polling units and parties; there is no hard-coded list of 50.
- Record unit totals and one vote count per party for each election.
- Automatically calculate party shares from valid votes and turnout from registered voters.
- Attach multiple procès-verbal (PV), representative, and other evidence images to each unit result.
- Mark each unit's result as awaiting, provisional, or verified from PV.
- Publish elections when ready; unpublished elections stay hidden from the public site.
