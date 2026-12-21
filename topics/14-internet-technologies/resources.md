# Topic 14 — Curated free resources

Checked 21 December 2026. All core explanations, slides and tasks are original and offline. External links need a network and may change. Read selected concepts, not entire technical standards; RFC implementation details exceed syllabus scope. No official questions, schemes or syllabus pages are mirrored.

## Authoritative curriculum and assessment
- [Cambridge 9618 overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/): use its syllabus/examination context, not a third-party topic list.
- [Official 2027–2029 syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf): version 3, printed p.33, §§14.1–14.2, rechecked before authoring. Four-layer TCP/IP; listed application protocols; circuit/packet switching and routers. Cite section numbers rather than copying objectives.
- [Official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/): access authorised material at its source. None is reproduced in this pack. See [component alignment](../../curriculum/assessment.md): Paper 3 is Advanced Theory; Paper 4 is Practical.

## Primary protocol references
- [RFC 1122 — communication layers](https://www.rfc-editor.org/info/rfc1122/), especially architecture discussion. Identify responsibility boundaries. Historical base specification with later updates listed; not a demand to learn every requirement.
- [RFC 9110 — HTTP semantics](https://www.rfc-editor.org/info/rfc9110/). Identify request/response meaning and distinguish protocol from a browser; technical details are optional extension.
- [RFC 959 — FTP](https://www.rfc-editor.org/info/rfc959/). Identify the file-transfer purpose and control/data distinction. Historical base protocol, not a secure deployment instruction.
- [RFC 5321 — SMTP](https://www.rfc-editor.org/info/rfc5321/). Follow mail transport/relay roles rather than treating all email operations as one protocol.
- [RFC 1939 — POP3](https://www.rfc-editor.org/info/rfc1939/). Compare retrieval and deletion decisions; avoid “always deletes”.
- [RFC 9051 — IMAP4rev2](https://www.rfc-editor.org/info/rfc9051/). Inspect mailbox access, flags and offline resynchronisation; distinguish access from submission.
- [BitTorrent BEP 3](https://www.bittorrent.org/beps/bep_0003.html). Read the introductory file-distribution explanation; compare source load with peer contribution. Use only freely licensed examples. No client installation, downloads or cryptographic implementation exercise is required.

## Two free video selections — §14.1 support
The [Code.org educational video library](https://code.org/en-US/resources/videos) lists the following under How the Internet Works, with play/download controls and a classroom/home free-use description:
1. **The Internet: IP Addresses & DNS** — pause to distinguish destination addressing from interpreting an application message. DNS background extends beyond the named §14 application protocols; it is context, not a replacement for them.
2. **The Internet: HTTP & HTML** — distinguish HTTP exchange rules from content and rendering. Ask learners to map a resource request to the four-layer trace and identify what the video does not explain about lower layers.

Listings and titles verified, not playback, duration, caption accuracy or offline download. Use student reading and original diagrams as the accessible offline alternative. Videos are supplementary and do not settle every circuit-switching objective. Teachers should check accessibility/availability before class. No video is embedded in the offline deck.

## Deliberate exclusions and honest limits
The Canterbury CS Field Guide chapter returned a temporary summer-closure restriction; it is not a required dependency. An attempted OpenLearn course path was unavailable and is not recommended here. No live network experimentation is necessary. Plain protocol names describe purposes, not modern security configurations. Do not infer speed, reliability or security guarantees from the synthetic Python models.
