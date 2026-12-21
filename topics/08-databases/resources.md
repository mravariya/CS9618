# Curated free resources — Topic 8

Primary pages/listings read 21 December 2026. These links are optional online enrichment; core slides/readings/labs work offline. External material has its own licence: link rather than copy. Video lecture listings were checked, but playback, captions, duration and regional availability were not tested. No account/payment is required to read the listed public course pages/docs at the check date. They can change; recheck before assigning.

## Authoritative alignment
- [Cambridge 9618 syllabus overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/): official course navigation, not an independent tutorial.
- [2027–2029 version 3 syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf): use sections 8.1–8.3, pp.25–27. Scope check: database concepts/normalisation, DBMS, and the SQL subset. DML scripts use at most two tables. This repository paraphrases explanations originally, not the syllabus objectives.
- [Official October 2026 update](https://www.cambridgeinternational.org/Images/747147-2027-2029-syllabus-update.pdf): identifies version 3 and its update; always pair it with the syllabus.
- [Official past-paper/specimen/examiner-report listing](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/): teacher selection from Cambridge's own listing. Older papers are practice, not proof of 2027 coverage. No papers/mark schemes are mirrored here. School Support Hub materials can require a school login; none was accessed for this pack.

## Executable lab documentation
- [Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html): connect(':memory:'), cursor execution/fetching, parameter placeholders, transactions and backup. Use the installed Python version's matching docs if API details differ. Read the placeholders/how-to and Connection.backup sections for Labs 3–5. A context manager handles transaction outcome, not connection closing.
- [SQLite foreign-key support](https://www.sqlite.org/foreignkeys.html): explains enabling enforcement per connection and parent/child constraints. Read section 2 before testing orphan rejection. This is why make_database explicitly sets PRAGMA foreign_keys=ON.
- [SQLite data types](https://www.sqlite.org/datatype3.html): type affinity, Boolean and date/time conventions. Read this to distinguish a syllabus type choice from SQLite's permissive storage. VARCHAR(n) does not automatically enforce its n bound.
- [SQLite ALTER TABLE](https://www.sqlite.org/lang_altertable.html): product-specific changes/limitations. Use ADD COLUMN for this pack; do not infer that SQLite can execute every other product's ALTER constraint syntax.

## Free video/course listings — teacher selects relevant parts
- [Harvard CS50 SQL 2024, Week 0: Querying](https://cs50.harvard.edu/sql/2024/weeks/0/): public lecture/video listing with notes on tables, DBMS, SELECT, WHERE, ordering and aggregates. Use after lesson 4 or for retrieval before lesson 5; ask students to write a projection/filter/sort prediction from our own fixture. Extra course content such as pattern matching is enrichment, not a new requirement of this pack.
- [Harvard CS50 SQL 2024, Week 1: Relating](https://cs50.harvard.edu/sql/2024/weeks/1/): public lecture/video listing for relationships, E-R diagrams, keys and joins. Use the key/relationship sections after lesson 2 and INNER JOIN discussion after lesson 5. Outer joins, subqueries and other advanced material in that course are beyond the assessed tasks here. Learners do not need to watch the whole lecture or create an edX account for the public listing.

Fallback for a blocked video: use the local reading's dependency walk-through, relationship diagram and query-output predictions. Do not make class access depend on streaming.

## What to trust for what
Cambridge sets syllabus/assessment scope; SQLite/Python document the lab implementation; Harvard provides optional explanations, not the Cambridge specification. All local questions, diagrams, datasets and rubrics are original. No third-party course assets, official questions or long excerpts are bundled. See [instructor](instructor.md) for lesson mapping and the warning about public teacher answers.
