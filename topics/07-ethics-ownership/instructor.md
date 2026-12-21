# Topic 7 instructor manual

Original six-lesson local plan, 60 minutes per lesson; not an official Cambridge scheme of work. Cambridge 9618, 2027–2029 version 3, section 7.1 Ethics and Ownership. Paper 1 focus; Paper 3 is Advanced Theory and Paper 4 the programming Practical. Prior learning: Topic 6 privacy/security distinctions; basic Python functions, dictionaries and testing. Respect diverse views; require evidence and duties, not personal disclosure or a single political position.

## Component evidence map
| Focus | Slides | Reading | Practice | Assessment |
|---|---|---|---|---|
| Professional ethics, stakeholders, consequences | 1–6 | Sections 1 and 7 | scenario cards, pre-class, review-plan reasoning | quiz 1–4; Q1 |
| BCS/IEEE, competence, responsible escalation, copyright | 7–12 | Sections 2–3 | Lab B inventory, confidentiality discussion | quiz 5–9; Q2–3 |
| FSF/OSI, shareware/commercial, licence choice | 13–18 | Section 4 | Lab A fictional-card filter | quiz 10–14; Q4 |
| AI concepts/applications and synthetic rate audit | 19–24 | Sections 5–6 | Lab C, limits of metrics | quiz 15–17; Q5–6 |
| Social/economic/environmental impacts | 25–30 | Section 6 | Lab D energy estimate, structured debate | quiz 18–19; Q6 |
| Evidence-based review and synthesis | 31–36 | Section 7/retrieval | Lab E, post-class and peer critique | quiz 20; Q1/Q6 |

## Lesson 1 — ethical reasoning, not slogans (slides 1–6)
0–8: collect pre-class predictions; distinguish a technical success from an appropriate deployment. 8–20: ethics/law/code/policy distinctions, with an action that could be legal yet intrusive. 20–32: appointment-system stakeholder map, including people without digital access. 32–43: analyse benefits/harms and who receives each. 43–54: model facts → duties → options → safeguards → recommendation → review. 54–60: exit ticket gives one uncertainty and an evidence request. Intervene when students equate profitable, legal and ethical. Stretch: compare two defensible recommendations with different conditions, not just opposing opinions. Evidence: quiz 1–4.

## Lesson 2 — professional responsibility and ownership (slides 7–12)
0–7: retrieve the decision framework. 7–18: BCS and IEEE as professional bodies; shared codes, learning, advice and accountability, with membership limitations. 18–30: competence/confidentiality scenario; groups propose an appropriate internal escalation without exposing personal data. 30–40: copyright expression versus abstract idea; why legislation/permission matters, with jurisdiction caveats. 40–53: Lab B records missing attribution metadata. 53–60: explain why complete metadata is not permission. Evidence: quiz 5–9. Avoid assertions that every programmer legally must join a body or that educational copying is automatically exempt. Do not ask students to investigate their employer/school's real licences.

## Lesson 3 — software rights and licence choices (slides 13–18)
0–8: price/right terminology sort. 8–20: FSF freedoms and OSI criteria: organisations, not licence names; overlap without treating all language as identical. 20–32: shareware, freeware, commercial and proprietary dimensions. 32–42: permissive MIT and copyleft GPLv3 examples at purpose/conditions level; defer real compatibility decisions to exact terms and qualified review. 42–54: Lab A fictional rights cards; add a written condition the filter misses. 54–60: recommend a choice for a modifiable school tool with a tradeoff. Evidence: quiz 10–14. Reteach “commercial means closed” and “source visible means open source”.

## Lesson 4 — AI applications and evidence (slides 19–24)
0–7: what task is associated with intelligent behaviour? 7–18: rule-based/learning approaches, training versus inference and the distinction between fluent output and truth. 18–30: groups match inputs/outputs to medical image assistance, translation, route planning and predictive maintenance; identify errors and accountable humans. 30–44: Lab C selection-rate calculations on invented groups; 0.30/0.50, gap 0.20 = 20 percentage points. 44–54: list missing context, uncertainty and other outcomes; avoid legal verdicts from a metric. 54–60: exit explanation of why equal rates do not prove every aspect of fairness. Evidence: quiz 15–17. No AI accounts or paid services required; no personal data sent to any model.

## Lesson 5 — impacts and environmental boundaries (slides 25–30)
0–8: retrieve one AI application and failure mode. 8–20: social benefits/risks and accessible alternatives. 20–31: economic productivity, changed work, retraining, supplier dependence and distribution of costs. 31–45: Lab D constant-power estimate and unit trace. 45–54: debate two appointment-assistant options, explicitly naming who benefits and who bears risk. 54–60: exit claim includes measurement boundary and missing evidence. Evidence: quiz 18–19. Do not let “AI is green” or “AI always destroys jobs” pass as supported analysis. Distinguish operating electricity from lifecycle/carbon estimates. Provide calculators only for optional lab support; the original written assessment uses simple arithmetic and assumes no calculator.

## Lesson 6 — review, recommendation and accountability (slides 31–36)
0–8: retrieval of duties and metric limits. 8–23: Lab E review-plan completeness tool, followed by HUMAN appraisal of its content. 23–35: peer review synthetic plans; distinguish factual disagreement from different weighting of justified concerns. 35–46: construct a recommendation with safeguards, accountable role and review trigger. 46–54: formative retrieval and an exam-style explain/justify response. 54–60: set post-class consolidation and a separate 50-minute assessment slot plus 10-minute reflection. Do not squeeze the 40-mark assessment into the lesson's remaining minutes. Add a coding clinic if five labs need more time; the suggested sequence is not mandated guided hours.

## Pedagogy and common misconceptions
- “Ethics is whatever I think.” Require affected stakeholders, duties, consequences, evidence and an explicit recommendation.
- “The boss ordered it.” Ask what professional responsibility and escalation remain; maintain confidentiality and use appropriate channels.
- “Membership guarantees ethical behaviour.” Ask what learning/code/accountability provide and what they cannot prove.
- “Credit permits copying.” Separate acknowledgement from permission and licence conditions.
- “FSF/OSI are licence names.” Name the organisations and distinguish an example licence.
- “Free means no price; commercial means proprietary.” Use a two-axis rights/price exercise and counterexamples.
- “GPL means every private change must be published.” Return to exact covered-work/conveying conditions; no general compatibility promises.
- “A rate gap is a verdict.” Require denominators, context, uncertainty, outcomes and human judgement.
- “kWh is carbon.” Require the boundary, units and missing generation/lifecycle data.
- “All fields filled means approved.” Supply an intentionally vague complete plan and critique its substance.

Use mini-whiteboards before reveals, paired reasoning and option cards that do not require a student's personal circumstances. Differentiate with a stakeholder grid and worked arithmetic; stretch with conflicting duties and evidence that would change a recommendation. Allow alternative defensible recommendations, not unsupported assertions. For explain/justify answers, reward causal links and contextual tradeoffs; do not mark political agreement.

## Preparation and distribution
Download ZIP, extract and open the repository index.html; select Topic 7 once complete, or open slides.html directly. GitHub shows source, not the running deck. Core deck is offline; linked resources/videos require internet. Check navigation, selector, Home/End, notes, reveals and all-slide print view before class. Use reading/printed cards when video access or captions are unsuitable. The public solutions, tests, quiz feedback, teacher notes and mark scheme must not be bundled into closed assessment handouts. Public practice questions are unsuitable as secure high-stakes exams without replacement.

Run python -m unittest -v test_solutions.py from this folder. The unchanged repository workflow checks complete/candidate packs, local links, offline assets, compileall and reference tests. Automation does not verify legal compliance, ethical quality, curriculum depth or universal correctness. See resources.md for primary-source links and inspection limits.
