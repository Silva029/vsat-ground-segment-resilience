# VSAT Ground-Segment Resilience Self-Assessment Checklist

**By Edinson Silva** — a practical, field-oriented checklist for operators of VSAT remote terminals, hub sites, and teleports who don't have an enterprise security team, covering both cybersecurity and GPS/PNT (positioning, navigation, timing) integrity. Built from hands-on ground-segment engineering experience and organized around the NIST Cybersecurity Framework (Identify, Protect, Detect, Respond, Recover). See the companion article, [`article.md`](./article.md), for the reasoning behind each category.

This is meant to be used site by site. It is not exhaustive, and it does not replace a professional security audit — it is a starting baseline for operators who currently have none, including the growing number of small operators deploying new satellite backhaul under federally funded rural-broadband programs.

A companion script, [`vsat_security_checklist.py`](./vsat_security_checklist.py), walks through this same list interactively and produces a simple maturity score.

## How to use this

For each item, mark: ✅ Done · ⚠️ Partial · ❌ Not done · N/A Not applicable. Anything marked ⚠️ or ❌ is a candidate for your next maintenance window.

## 1. Identify

- [ ] Every VSAT remote terminal (modem, antenna controller, router/CPE) you operate is in a written inventory, including make, model, firmware version, and physical location.
- [ ] Every hub-site component (baseband, NMS server, monitoring system) is in the same inventory.
- [ ] You know which of your terminals were installed or configured by a prior team, vendor, or subcontractor, and have reviewed their configuration rather than assuming it's correct.
- [ ] You have a current network diagram showing management-plane and customer-data-plane paths for at least your largest sites.
- [ ] You know which third-party devices (agricultural sensors, SCADA/telemetry units, IoT gateways, VoIP equipment) are connected behind each terminal.
- [ ] You know which sites depend on GPS-derived timing/positioning for antenna pointing or carrier synchronization, and whether any backup timing reference (local oscillator/holdover) exists.

## 2. Protect

- [ ] No terminal or hub component is running factory-default administrator credentials.
- [ ] Administrator credentials are unique per site or per device, not shared across your entire fleet.
- [ ] Telnet and unauthenticated HTTP management interfaces are disabled wherever an encrypted alternative (SSH, HTTPS) exists.
- [ ] Management-plane traffic (modem configuration, NMS access) is segmented from customer data traffic — at minimum via separate VLANs, ideally via separate physical or logical networks.
- [ ] Multi-factor authentication is enabled on any remote/cloud-based NMS or management portal that supports it.
- [ ] Firmware updates are applied on a defined schedule rather than only when something breaks, and are downloaded only from the vendor's verified source.
- [ ] Physical access to remote terminal enclosures and console ports is restricted where feasible (locked enclosures, tamper-evident seals), and you have a defined response if tampering is found.
- [ ] Any third-party device connected behind a VSAT terminal has its own authentication and is not relying on "it's a private satellite link" as its only protection.
- [ ] Where GNSS receivers support it, multi-constellation reception and any available anti-spoofing features are enabled rather than relying on single-constellation civilian GPS alone.

## 3. Detect

- [ ] Failed and successful administrator login attempts on hub and NMS systems are logged.
- [ ] Someone reviews those logs on a defined schedule (even monthly is better than never).
- [ ] Configuration changes to hub or terminal equipment generate an alert or are otherwise noticed promptly.
- [ ] You have a way to notice when a remote terminal goes offline unexpectedly or outside its normal pattern.
- [ ] You have a way to notice a sudden, unexplained jump in a terminal's GPS-derived position or time — a classic spoofing signature — rather than assuming GNSS output is always trustworthy.

## 4. Respond

- [ ] You have a short, written procedure for what to do if a terminal is found to be compromised, misconfigured by an unauthorized party, or physically tampered with.
- [ ] That procedure names who is responsible for isolating the affected device from the rest of the network.
- [ ] You have a point of contact at each equipment vendor for reporting suspected firmware or hardware compromise.
- [ ] You have a simple procedure for a site whose GPS/timing reference looks wrong — fall back to holdover/local oscillator if supported, and flag the site rather than letting it keep operating silently on bad timing.

## 5. Recover

- [ ] Configuration backups exist for hub-site equipment and are stored somewhere other than on the device itself.
- [ ] Configuration backups exist for your standard remote-terminal build, so a wiped or replaced unit can be restored quickly.
- [ ] You have tested restoring from at least one backup in the last twelve months.

## Scoring (optional)

Count ✅ = 2 points, ⚠️ = 1 point, ❌ = 0 points, N/A = excluded from the total.

- **80–100%**: Solid baseline. Focus on formalizing what you already do informally.
- **50–79%**: Typical for a small operator. Prioritize Protect items first — they close the most common real-world gaps.
- **Below 50%**: Start with credentials, segmentation, and an inventory — in that order. These three items address the majority of documented ground-segment incidents.
