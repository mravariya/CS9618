# Topic 14 — Internet technologies

Status: COMPLETE — 21 December 2026. Original independent teaching aligned to Cambridge 9618 2027–2029 syllabus version 3, in order **14.1 Protocols → 14.2 Circuit switching, packet switching**. A Level Paper 3 Advanced Theory; Paper 4 is the programming Practical. Not a Cambridge publication.

## Teach from this pack
Download/extract the complete repository ZIP and open the [classroom launcher](../../index.html); choose Topic 14. GitHub previews HTML source, not running slides. The [36-slide offline interactive deck](slides.html) uses no server, packages or external assets. Start with the [six-lesson instructor manual/component map](instructor.md) and [student reading](reading.md).

## Materials
- [Pre-class](pre-class.md) and [post-class](post-class.md) tasks with separated feedback.
- [Five Python labs/challenges](practicals.md), [starter](starter.py), [reference](solutions.py), [28 test methods](test_solutions.py). Standard library, Python 3.10-compatible syntax on a supported installation.
- [20 formative checks](quiz.md), [original 40-mark assessment](assessment.md), [separate original marking guidance](mark-scheme.md).
- [Curated primary references and two free video selections](resources.md), plus official Cambridge syllabus and past-paper listings. Listings were checked, not playback/captions.

## Scope and limits
Official version 3 printed p.33 was read before authoring. 14.1 shared protocol rules; stack rationale; Application, Transport, Internet and Link responsibilities plus host-to-host encapsulation; HTTP, FTP, POP3, IMAP, SMTP and BitTorrent purposes; then 14.2 circuit phases, reservation/admission, benefits/drawbacks/applications; packet sharing, headers, forwarding/queues, routing, reordering/loss/reconstruction and conditional resilience.

Labs are synthetic in-memory models only: conceptual nested layers/service selection, mailbox state/snapshots, numbered byte envelopes, global unweighted directed fewest-hop routes, and one-bottleneck circuit arithmetic. No live sockets, email, peer downloads, capture, credentials, real TCP encoding/recovery, routing convergence, queue timing or throughput prediction. Packet numbering is a model of reconstruction, not an IP-header claim. Strict reassembly rejects duplicates/missing envelopes rather than implementing transport recovery. Mail snapshots do not implement POP3 or IMAP; POP3 may retain server copies and IMAP may cache offline. Alternative paths help only if usable and forwarding adapts. Plain protocol names do not recommend insecure deployments.

Tests check selected contracts, not all inputs or written explanations. Teacher notes, reveals, tests, solutions and guidance are public and cannot be hidden from learners; remove from closed handouts. All questions, explanations and marking guidance are original. Official material is linked, not mirrored.

## Verification — 21 December 2026
The unchanged read-only validation workflow passed the full 13-artefact candidate in [run 246](https://github.com/mravariya/CS9618/actions/runs/50759137084), [commit](https://github.com/mravariya/CS9618/commit/8d1f7a27dead9244aa3ae1b5345c4fa22a71c148). The raw job log showed all 28 Topic 14 CommunicationTests methods passing, Ran 28 tests / OK, followed by the repository-wide PASS for gates, local links, offline assets and reference tests. The reading diagrams and stricter invalid-input checks subsequently passed [run 249](https://github.com/mravariya/CS9618/actions/runs/50760571220), [commit](https://github.com/mravariya/CS9618/commit/a7927b911d973f272972b6a13466b5117571455d), before gate upgrade.

Committed-source private previews loaded the public source and checked all 36 selectors at 390px and 1280px with no horizontal overflow (including revealed feedback/notes checks). Previous/Next, Home/End, arrows, notes on/off and Show all/return worked in the desktop audit; phone clicks exercised navigation, feedback and notes. The phone four-layer table and desktop alternate-route diagram were visually inspected. No script/load errors were reported. Nothing was published; core slides have no network assets. Actual local ZIP extraction, video playback and caption accuracy were not tested.

All 13 artefacts matched authored committed source after trimming only editor-added trailing whitespace; the refined reading/code/tests were checked at the refined commit (resource content had matched the earlier unchanged commit). Topics 1–13 retained unchanged; Topics 15–20 remain SKELETON ONLY. Continue with Topic 15, confirming the official scope before writing.
