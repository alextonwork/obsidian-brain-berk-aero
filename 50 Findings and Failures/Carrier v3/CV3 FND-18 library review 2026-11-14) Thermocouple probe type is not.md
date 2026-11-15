---
aliases:
  - "CV3 FND-18"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-18 library review 2026-11-14) Thermocouple probe type is not

**Board:** [[Carrier v3]]  
**Record:** `FND-18` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | note |
| Finding | (library review 2026-11-14) [[Thermocouple]] probe type is not fixed. Grounded or exposed junctions touching the motor case or stand can make [[Ground loop\|ground loops]] or push the [[MAX31856]] inputs out of range |
| Source / rule | SRC-034 (SBAA274A s1.2.3) |
| Requirements | [[CV3 TMP-001 4 x MAX31856 (Type K) on SPI0 (111213), CS 2345\|TMP-001]] |
| v3 change | Buy ungrounded-junction Type K probes; no board change |
| Evidence | - |
| Evidence status | procurement note |
| Human acceptance | accepted as a recommendation (2026-11-14, review thread, delegated by bro): use ungrounded-junction Type K probes. Buying them is a spending step and stays with bro. Probes already owned can be used if a meter shows the sheath is open-circuit to both leads |
