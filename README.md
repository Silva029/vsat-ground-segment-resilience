# VSAT Ground-Segment Resilience

A technical article and a practical self-assessment checklist on resilience — cybersecurity and GPS/PNT integrity — for VSAT ground-segment infrastructure: the terminals, hub systems, and teleports that carry satellite connectivity for rural broadband, agriculture, and emergency communications, including the growing wave of federally funded rural satellite backhaul (BEAD).

Written from the perspective of about a decade of hands-on VSAT ground-segment engineering across Latin America, combined with formal cybersecurity training.

## Contents

- [`article.md`](./article.md) — *Securing the Ground Segment: Cybersecurity and GPS/PNT Resilience for America's Satellite-Connected Rural Networks*
- [`CHECKLIST.md`](./CHECKLIST.md) — a field-oriented resilience self-assessment checklist for VSAT operators, organized around the NIST Cybersecurity Framework
- [`vsat_security_checklist.py`](./vsat_security_checklist.py) — an interactive command-line version of the checklist that scores your results and saves a report

## Quick start

```bash
python3 vsat_security_checklist.py --site "My Teleport"
```

## Why this exists

Ground-segment equipment is usually built for reliability and field-installability, not security or GPS/timing integrity — and most public guidance for satellite systems focuses on the spacecraft, not the terminal on the rooftop. With BEAD-funded rural broadband driving a historic wave of new satellite ground terminals, that gap is growing faster than the workforce available to close it. This project is a starting point for operators who don't have a dedicated security team.

## License

Feel free to use and adapt the checklist for your own operations. Attribution appreciated.
