#!/usr/bin/env python3
"""
VSAT Ground-Segment Resilience Self-Assessment
Author: Edinson Silva

An interactive companion to CHECKLIST.md. Walks a VSAT operator through a
plain-language resilience self-assessment covering both cybersecurity and
GPS/PNT (positioning, navigation, timing) integrity, organized around the
NIST Cybersecurity Framework (Identify, Protect, Detect, Respond, Recover),
scores the result, and saves a timestamped report.

This is a self-assessment aid for small operators without a dedicated
security team. It does not replace a professional audit.

Usage:
    python3 vsat_security_checklist.py
    python3 vsat_security_checklist.py --site "Teleport A"
    python3 vsat_security_checklist.py --report-dir ./reports
"""

import argparse
import datetime
import json
import sys

CHECKLIST = {
    "Identify": [
        "Every VSAT remote terminal (modem, antenna controller, router/CPE) is in a written inventory (make, model, firmware, location).",
        "Every hub-site component (baseband, NMS server, monitoring system) is in that same inventory.",
        "Configurations from any prior team, vendor, or subcontractor have been reviewed, not just assumed correct.",
        "A current network diagram exists showing management-plane vs. customer-data-plane paths for major sites.",
        "Third-party devices (sensors, SCADA/telemetry, IoT gateways, VoIP) connected behind each terminal are documented.",
        "Sites depending on GPS-derived timing/positioning are known, along with whether any backup timing reference exists.",
    ],
    "Protect": [
        "No terminal or hub component is running factory-default administrator credentials.",
        "Administrator credentials are unique per site/device, not shared fleet-wide.",
        "Telnet and unauthenticated HTTP admin interfaces are disabled where an encrypted alternative exists.",
        "Management-plane traffic is segmented from customer data traffic (VLANs at minimum).",
        "Multi-factor authentication is enabled on remote/cloud NMS or management portals that support it.",
        "Firmware updates follow a defined schedule and come only from the vendor's verified source.",
        "Physical access to remote terminal enclosures/console ports is restricted, with a defined tamper response.",
        "Third-party devices behind a VSAT terminal have their own authentication, independent of link privacy.",
        "Multi-constellation GNSS reception and any available anti-spoofing features are enabled where supported.",
    ],
    "Detect": [
        "Failed and successful administrator logins on hub/NMS systems are logged.",
        "Someone reviews those logs on a defined schedule.",
        "Configuration changes to hub or terminal equipment generate an alert or are noticed promptly.",
        "Unexpected terminal outages or off-pattern behavior are noticed, not just reported by customers.",
        "Sudden, unexplained jumps in a terminal's GPS-derived position or time are noticed, not assumed trustworthy.",
    ],
    "Respond": [
        "A short written procedure exists for a compromised, misconfigured, or tampered terminal.",
        "That procedure names who is responsible for isolating the affected device.",
        "A vendor point of contact exists for reporting suspected firmware/hardware compromise.",
        "A simple procedure exists for a site whose GPS/timing reference looks wrong (fall back to holdover, flag the site).",
    ],
    "Recover": [
        "Hub-site configuration backups exist and are stored off the device itself.",
        "A standard remote-terminal configuration backup exists for quick restoration.",
        "A backup restore has been tested in the last twelve months.",
    ],
}

SCORE_MAP = {"y": 2, "yes": 2, "p": 1, "partial": 1, "n": 0, "no": 0, "na": None, "n/a": None}


def ask(question: str) -> tuple:
    """Prompt until a valid answer is given. Returns (label, points|None)."""
    while True:
        raw = input(f"  {question}\n    [y]es / [p]artial / [n]o / [na] not applicable: ").strip().lower()
        if raw in SCORE_MAP:
            return raw, SCORE_MAP[raw]
        print("    Please answer y, p, n, or na.")


def run_interactive():
    print("VSAT Ground-Segment Resilience Self-Assessment")
    print("=" * 48)
    print("Answer each item for one site or system at a time.\n")

    results = {}
    total_points = 0
    total_possible = 0

    for function, items in CHECKLIST.items():
        print(f"\n-- {function} --")
        results[function] = []
        for item in items:
            label, points = ask(item)
            results[function].append({"item": item, "answer": label})
            if points is not None:
                total_points += points
                total_possible += 2

    pct = (total_points / total_possible * 100) if total_possible else 0.0
    return results, total_points, total_possible, pct


def band(pct: float) -> str:
    if pct >= 80:
        return "Solid baseline — formalize what you already do informally."
    if pct >= 50:
        return "Typical for a small operator — prioritize Protect items first."
    return "Start with credentials, segmentation, and inventory, in that order."


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--site", default="unspecified-site", help="Label for the site/system being assessed")
    parser.add_argument("--report-dir", default=".", help="Directory to write the JSON report into")
    args = parser.parse_args()

    try:
        results, points, possible, pct = run_interactive()
    except (KeyboardInterrupt, EOFError):
        print("\nAborted — no report saved.")
        sys.exit(1)

    print("\n" + "=" * 48)
    print(f"Score: {points}/{possible} ({pct:.0f}%)")
    print(band(pct))

    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    report = {
        "site": args.site,
        "timestamp": timestamp,
        "score_points": points,
        "score_possible": possible,
        "score_percent": round(pct, 1),
        "results": results,
    }
    out_path = f"{args.report_dir.rstrip('/')}/vsat-resilience-report-{args.site}-{timestamp}.json"
    try:
        with open(out_path, "w") as f:
            json.dump(report, f, indent=2)
        print(f"\nReport saved to {out_path}")
    except OSError as e:
        print(f"\nCould not save report ({e}); printing JSON instead:\n")
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
