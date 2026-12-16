# Securing the Ground Segment: Cybersecurity and GPS/PNT Resilience for America's Satellite-Connected Rural Networks

**By Edinson Silva | Satellite communications engineer · Cybersecurity (A.S.), Lumos College**

## Why I'm writing this

For about a decade, I worked on the side of satellite communications that most cybersecurity conversations skip over: the ground segment — the VSAT terminals, hub systems, and teleports that actually turn a satellite signal into a usable internet, voice, or data connection for the person at the end of the link. Over that time I helped design, install, and operate VSAT infrastructure across Latin America on platforms including iDirect, Gilat, Newtec, and Hughes — connecting mobile network backhaul to remote islands, extending cellular coverage into places terrestrial fiber will never reach, linking fishing fleets to shore, and provisioning satellite connectivity for government and rural-access programs.

Almost none of that infrastructure was built with a serious threat model in mind. It was built to be reliable, to survive weather and power outages, and to be installed by a two-person field crew in a location with no IT department nearby. Security — both the cybersecurity of the equipment and the integrity of the GPS/timing signals it depends on — was, at best, an afterthought bolted on later.

I recently completed an Associate of Science in Cybersecurity to formalize what a decade in the field had already taught me informally. This piece lays out two threats to the ground segment that are usually discussed separately but that I think belong together, because they hit the same infrastructure, the same operators, and — right now — the same historic wave of new deployment: cyber intrusion, and GPS/positioning-navigation-timing (PNT) interference.

## The ground segment is the part nobody threat-models

Public conversation about "satellite cybersecurity" tends to focus on the spacecraft: could someone command a satellite, jam its uplink, or interfere with its orbit. NIST Interagency Report 8401, published in December 2022, applies the NIST Cybersecurity Framework specifically to the *mission operations centers* that command and control satellites — useful, but it's not where most people actually touch this infrastructure.

For the overwhelming majority of people who depend on satellite connectivity — a rural school, a fishing cooperative, a farm running remote soil sensors, a county emergency-management office, a small WISP serving a mountain community — the part of the system they touch, and the part most likely to be poorly secured, is the ground segment: the VSAT antenna and modem on a rooftop or a pole, the hub equipment at a teleport, and the management network tying it together. That's the layer with the least dedicated federal guidance, and it's the layer I know from the inside.

## Why this matters at national scale, right now

This isn't an abstract concern. The federal Broadband Equity, Access, and Deployment (BEAD) program is currently distributing $42.45 billion to connect unserved and underserved communities nationwide, and a meaningful share of the hardest-to-reach areas — mountains, islands, remote terrain where fiber is impractical — will be connected using satellite backhaul. Every one of those new ground terminals is new attack surface, installed largely by small operators who do not have in-house security or RF-integrity staff. The ground segment isn't a niche concern anymore; it's about to become dramatically larger, dramatically faster, than the workforce available to secure it.

## What actually goes wrong at the ground segment: cybersecurity

Independent security research on satellite terminals has been sounding this alarm for over a decade, and the pattern repeats across vendors and terminal types. In 2014, IOActive researcher Ruben Santamarta presented Black Hat research documenting hard-coded credentials, undocumented backdoor authentication mechanisms, unencrypted proprietary protocols, and missing patch mechanisms across SATCOM terminals from vendors including Cobham/Thrane & Thrane, Hughes, Harris, JRC, and Thuraya — spanning aviation, maritime, and land-mobile satellite equipment. A 2018 follow-up found hundreds of the same class of exposed terminal still reachable and unpatched on the public internet years later.

From my own field experience operating VSAT hub and remote systems, the recurring, everyday weaknesses fall into a few consistent categories:

- **Default and shared credentials**, especially at remote, unstaffed sites.
- **Flat network design**, where management traffic and customer data traffic share the same VLAN or IP space.
- **Unencrypted or weakly authenticated management protocols** — Telnet and unauthenticated HTTP admin panels are still common on lower-cost CPE used in high-volume rural rollouts.
- **No verified firmware update path**, so a compromised update can persist indefinitely.
- **Physical exposure** — a remote terminal on an open rooftop or pole has essentially no access control.
- **Third-party equipment riding the link unsecured** — agricultural sensors, SCADA/telemetry units, and IoT devices connected behind a VSAT router on the assumption that "it's a private satellite link, so it's safe." It isn't, once the ground terminal is compromised.

On February 23–24, 2022 — the eve and opening hours of Russia's invasion of Ukraine — a cyberattack using wiper malware known as AcidRain disabled tens of thousands of Viasat KA-SAT satellite modems across Europe, disrupting Ukrainian military and government communications and, as an unintended side effect, remote monitoring for thousands of wind turbines in Germany. The U.S., EU, and UK formally attributed the attack to Russia in May 2022. Three weeks after the incident, on March 17, 2022, CISA and the FBI jointly published an advisory, *Strengthening Cybersecurity of Satellite Communications Network Providers and Customers*, warning that a single successful intrusion into ground infrastructure can cascade into every downstream customer network.

## What also goes wrong at the ground segment: GPS and timing

Cybersecurity isn't the only resilience gap. VSAT hubs and remote terminals depend on precise GPS-derived timing and positioning for antenna pointing, carrier synchronization, and network timing — and GPS signals are weak, unauthenticated by design in their civilian form, and increasingly easy to spoof or jam with low-cost equipment. This is no longer a theoretical concern to federal policymakers: a presidential executive order, *Strengthening National Resilience Through Responsible Use of Positioning, Navigation, and Timing Services*, directs federal agencies and critical-infrastructure operators to build resilience against GPS disruption, and the Cybersecurity and Infrastructure Security Agency maintains PNT resilience as a standing critical-infrastructure topic area. A spoofed or jammed timing source at a satellite hub doesn't just degrade service — it can silently misdirect a network's sense of time and location, which is a harder failure to detect than an outright outage.

Ground-segment operators rarely treat GPS/PNT integrity as a security problem at all; it's usually filed under "ordinary RF troubleshooting." Folding it into the same resilience conversation as cybersecurity — because the operators, the equipment, and the consequences overlap — is, as far as I can tell, not how this is usually framed, and I think it should be.

## A realistic, low-cost baseline for operators who can't afford a SOC

Large national carriers can build a security operations center around their SATCOM infrastructure. Rural ISPs, agricultural cooperatives, tribal utilities, and county emergency-management agencies generally cannot. Mapped to the NIST Cybersecurity Framework's five functions, with both threat categories included:

- **Identify.** Inventory every VSAT modem, hub component, and NMS endpoint, including anything installed by a previous team or vendor. Note which sites rely on GPS for timing/pointing with no backup reference.
- **Protect.** Replace every default credential at first touch. Segment management-plane traffic from customer data traffic. Disable Telnet and unauthenticated HTTP admin access wherever an alternative exists. Where equipment supports it, enable any available anti-spoofing or multi-constellation GNSS receiver options rather than relying on single-constellation civilian GPS alone.
- **Detect.** Log admin-interface login attempts and configuration changes. For timing integrity, watch for sudden, unexplained jumps in GPS-derived position or time — a classic spoofing signature — rather than assuming a GPS receiver's output is always trustworthy.
- **Respond.** Have a written, tested plan for a compromised or physically tampered terminal, and a separate, simple plan for "what do we do if this site's GPS reference looks wrong" (fall back to a local oscillator/holdover mode if the hardware supports it; flag the site rather than silently continuing to operate on bad timing).
- **Recover.** Keep offline, verified backups of hub and terminal configurations so a wiped or corrupted device can be restored quickly.

None of this requires an enterprise budget. It requires treating the ground segment — its network security and its timing integrity alike — as the critical infrastructure it already is, rather than as "just a modem antenna on a pole."

## Where this leaves me

I'm continuing to develop this work — including a practical, field-oriented security self-assessment checklist for VSAT ground-segment operators, published alongside this article — because I think there's a real, underserved need at the intersection of what I actually know: how this equipment is built and installed in the real world, how to think about it as an attacker or an auditor would, and how to think about the integrity of the GPS signal it depends on as its own security problem rather than routine RF troubleshooting. If you operate, install, or depend on VSAT infrastructure — especially as part of the current wave of federally funded rural buildout — I'd welcome the conversation.

## References

- CISA & FBI, [Strengthening Cybersecurity of Satellite Communications Network Providers and Customers](https://www.cisa.gov/), March 17, 2022.
- NIST, [Interagency Report 8401 — Satellite Ground Segment: Applying the Cybersecurity Framework to Satellite Command and Control](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=935449), December 2022.
- IOActive, [SATCOM Terminals: Hacking by Air, Sea, and Land](https://ioactive.com/pdfs/IOActive_SATCOM_Presentation_Black_Hat_2014.pdf), Black Hat USA, 2014.
- IOActive, [Missed Calls for SATCOM Cybersecurity: SATCOM Terminal Cyberattacks Open the War in Ukraine](https://www.ioactive.com/missed-calls-for-satcom-cybersecurity/).
- Reporting on the 2022 Viasat KA-SAT / AcidRain incident and its May 2022 attribution to Russia by the U.S., EU, and UK.
- The White House, Executive Order, *Strengthening National Resilience Through Responsible Use of Positioning, Navigation, and Timing Services*; CISA, [Positioning, Navigation, and Timing](https://www.cisa.gov/topics/risk-management/positioning-navigation-and-timing).
- NTIA, [Broadband Equity, Access, and Deployment (BEAD) Program](https://www.ntia.gov/funding-programs/high-speed-internet-programs/broadband-equity-access-and-deployment-bead-program) — $42.45 billion nationwide broadband-equity program.

*Edinson Silva is a satellite communications engineer with a background in VSAT ground-segment design and operations across Latin America, and a recent graduate of Lumos College's cybersecurity program. Connect on LinkedIn or follow ongoing work on [GitHub](https://github.com/Silva029/vsat-ground-segment-resilience).*
