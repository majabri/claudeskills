---
name: "isaca-cpe-sync"
description: "Sync Amir's ISACA CPE (CRISC, CISM) from his yearly ISACA-ISC2 tracker into MyISACA, then tick Reported to ISACA. Use when he asks to update, sync, push or report only his ISACA CPE."
---

# ISACA CPE sync (ISACA only)

This is the ISACA-only run of **isaca-isc2-cpe-sync**. Load that skill and follow it with only the ISACA part:

- Tracker: the yearly Google Sheet `<YYYY> ISACA-ISC2 Tracker` in My Drive > Projects > Updating CPE > Trackers (2026: spreadsheet id `1mlqbLslqwRQBjht5W6k9pbf-YhW0JMJd_OwvG6nF42M`). The old Claude Sheet artifact is retired.
- Pick rows where G (ISACA impact) is `CRISC + CISM`, `CRISC only` or `CISM only` and L (Reported to ISACA) is not TRUE.
- Do steps 2, 3, 5, 6 and 7 of isaca-isc2-cpe-sync for those rows; skip everything about ISC2 and column K.
- Same rules: built-in browser only, stop at any sign-in or security page, Amir's yes before saving, tick L only after the record shows under applied hours.
