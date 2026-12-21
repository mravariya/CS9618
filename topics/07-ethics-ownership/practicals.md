# Topic 7 practicals and challenges

Five safe Python 3.10+ labs supporting human reasoning, not replacing it. Use only invented option cards, components, groups and plans. No personal data, real procurement, legal interpretation, AI-service calls or network access. All functions use the standard library. A passing result is never ethical approval or a compliance certificate.

## Setup and assessment evidence
Place starter.py, solutions.py and test_solutions.py in a local working folder. Run python -m unittest -v test_solutions.py there; expect 28 reference methods. Record command, Python version and results. In a separate folder, copy the tests and change their import from solutions to starter while implementing your own functions. Do not edit repository reference tests to hide failures. Each lab requires predicted normal/boundary/invalid outcomes, actual evidence and a written limitation. Finish coding in the extra clinic slot if needed; class discussion must not disappear into debugging.

## Lab A — filter supplied fictional permission cards (25 minutes)
Implement eligible(card, required, budget). card is a dictionary containing cost (a finite nonnegative int/float, not bool) and rights (list/tuple/set of strings). required is also a list/tuple/set of strings. budget follows the numeric cost rule. Raise ValueError for missing/invalid specified fields. Return True only if cost <= budget and all required labels are present. Labels are case-sensitive; ignore extra card fields, and do not silently infer rights.

Invented cards, NOT real licences:
- Cedar: cost 0; rights run, study, modify, share.
- Birch: cost 20; rights run; includes a supplied support claim that the function does not evaluate.
- Willow: cost 5; rights run, study; evaluation-only according to a separate condition not represented in this simplified schema.

For needs {study,modify}, budget 10, Cedar matches the supplied facts; Birch and Willow do not. With empty needs and budget zero, a zero-cost card passes this filter, but has not been approved for any real use. Test exact budget equality, a missing right, wrong field type, negative cost and non-finite values. Do not feed real licence text into this model and claim it has interpreted obligations.

Challenge: write a HUMAN review note listing conditions this schema leaves out (version, distribution conditions, trial period, compatibility, support scope). Explain why Willow could pass a different filter and still be unsuitable for permanent deployment.

## Lab B — attribution inventory gaps (25 minutes)
Implement missing_credit(records). Each synthetic record is a dictionary with a nonempty string name; otherwise raise ValueError. Inspect source, version, licence and credit, in that order. Treat absent, nonstring or whitespace-only fields as missing. Return (name, missing_fields) tuples only for incomplete records, in input order. Do not mutate records. Empty input returns [].

Example: [{name:'Icon A', source:'local card', version:'1', licence:'Fictional'}] returns [('Icon A',['credit'])]. A record with only name returns all four missing fields. Complete metadata does not establish that permission exists or that notices satisfy real terms. A creator credit does not replace permission.

Challenge: create a complete-looking but unverified record. Write what a responsible reviewer would check at the authoritative source. Do not copy a third-party image or licence into your project for this exercise.

## Lab C — synthetic AI selection-rate audit (30 minutes)
Implement selection_rate(selected,total). Both must be actual integers (not bool), total > 0, 0 <= selected <= total; otherwise raise ValueError. Return selected/total. Implement rate_gap(a_selected,a_total,b_selected,b_total) as the absolute difference of the two rates; propagate invalid-count errors.

For A: 30/100 and B: 10/20, rates are 0.30 and 0.50; gap = 0.20, or 20 percentage points. 0.20 is not itself 20 percent of either group's rate. Test zero selected, all selected, zero total, selected > total and bool inputs. Use approximate floating-point assertions where appropriate.

Challenge: present the rates with denominators and a short uncertainty note. List at least three unanswered questions (data collection, group size/context, relevant outcomes, other fairness criteria). Neither a gap nor equal rates automatically settles fairness or legal compliance. Do not infer findings about real demographic groups.

## Lab D — a bounded operating-energy estimate (25 minutes)
Implement energy_kwh(watts,hours,runs=1). watts/hours must be finite nonnegative ints/floats, not bool; runs must be a nonnegative actual integer. Raise ValueError on invalid inputs. Return watts*hours*runs/1000. Include zero and fractional-hour tests; do not round internally.

At 250 W, 2 hours, 4 runs: 2 kWh. At 100 W for half an hour: 0.05 kWh. This assumes constant measured power for the specified activity. It excludes cooling, networking, idle operation, manufacture/disposal and electricity generation. Do not call it a lifecycle carbon footprint.

Challenge: compare two fictional deployment schedules with a common boundary. Identify a change in scale that could reverse the apparent energy saving. Recommend what must be measured before a real environmental claim; no live device monitoring is needed.

## Lab E — check a review plan for missing evidence fields (30 minutes)
Implement review_gaps(plan) for a dictionary, else ValueError. Require nonempty string text under stakeholders, evidence, risks, safeguards, owner and review_trigger. Return missing/blank/nonstring field names in exactly that order; ignore extra fields. Empty plan returns all six. Do not assign an ethical score or approve deployment.

Build a fictional appointment-reminder plan. Name excluded users as well as staff; distinguish measured evidence from assumptions; identify a privacy/access risk, an alternative channel, an accountable role and a stop/review trigger. A fully filled plan returns [], but the text may still be false or inadequate. Humans must evaluate substance and consult affected people.

Challenge: swap plans with a partner. Use the function for completeness only, then write a reasoned human recommendation and one disagreement that requires more evidence. Do not collect classmates' personal experiences or infer sensitive details.

## Teacher review
For each lab, look for correct interface/validation; explicit normal/boundary/invalid predictions; results matching worked examples; and a limitation connected to the decision. The source reading and separate assessment test reasoning beyond code. Green sample tests do not prove correct behaviour for all inputs, permission to reuse software, fairness, sustainability or ethical acceptability.
