# Topic 7 student reading — Ethics and ownership

Original independent teaching for Cambridge 9618, 2027–2029 version 3, section 7.1. Main assessment: Paper 1. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. See resources.md for the official syllabus and checked primary sources. These general educational examples are not jurisdiction-specific legal advice.

## 1. Why a computing professional needs ethics

Software can change who receives an appointment, who gets a job interview and whose personal information becomes visible. A technically successful system can still harm people. Ethics is reasoned judgement about responsible conduct and effects on others, not simply an individual's preference or whatever increases profit. Law establishes enforceable requirements in a jurisdiction; professional codes establish commitments for members; organisational policies set local rules. These can overlap, but compliance with one does not automatically satisfy all the others. An action can be legal yet unfair or intrusive. A manager's request does not remove a developer's responsibility to raise a serious safety concern.

A professional should be honest about evidence and limitations, work within competence, respect confidential information and intellectual work, avoid unmanaged conflicts, and consider public welfare. Ethical conduct can build trust, reduce harm and avoid expensive redesign. It may also require time, money or refusing a shortcut. Unethical conduct can harm users, undermine trust, damage careers and organisations, and potentially breach legal or contractual duties. Evaluate consequences for affected people rather than assuming the cheapest option is best or every difficult decision has a cost-free answer.

### A repeatable reasoning process
1. Establish facts and uncertainties: what is known, inferred or missing?
2. Identify stakeholders, including people with little power or no direct contract.
3. Identify duties and rights: safety, privacy, accessibility, honesty, ownership and applicable policy/law.
4. Compare options, their benefits, harms and distribution of consequences.
5. Recommend a proportionate action, justify it with evidence, add safeguards, and state what would trigger review.

For an appointment-priority system, stakeholders include patients, clinicians, administrators, developers and people unable to use the digital interface. A faster service is a benefit, but excluding people without internet access is a harm. A defensible recommendation might be a limited monitored trial with a non-digital route, rather than immediate universal deployment or a blanket claim that automation is always wrong.

## 2. Professional bodies: BCS and IEEE

BCS (The Chartered Institute for IT, historically the British Computer Society) and IEEE (Institute of Electrical and Electronics Engineers) are examples of professional bodies relevant to computing. Their codes provide a shared framework beyond the interests of one employer. The BCS code addresses public interest, competence/integrity, duties to relevant authority and duties to the profession. IEEE's code includes public welfare, honest statements, competence, fair treatment and support for ethical behaviour. Read the provider's current wording through resources.md; this reading paraphrases ideas, not the codes themselves.

Joining an appropriate body can give a practitioner a recognised code to work with, professional learning, a community for advice, peer expectations and accountability under that body's procedures. Membership is not proof that every action is ethical and is not a substitute for technical competence or law. Do not claim membership is legally required for every programmer or that a body automatically guarantees compensation to every harmed user. A code helps articulate a concern: it does not mechanically decide every conflict.

Worked scenario: a developer discovers that a clinic export excludes patients with no email address. The deadline is tomorrow. Quietly hiding the issue protects the deadline but misrepresents evidence and risks unequal access. A responsible response is to document the reproducible problem with synthetic/anonymised evidence, inform the accountable team, explain impact and uncertainty, propose a safe temporary process and escalate through an appropriate route if unresolved. Do not disclose patient records publicly in the name of transparency. Confidentiality and the public interest need careful handling, not an impulsive data leak.

## 3. Copyright: why permission matters

Writing and maintaining software requires effort. Copyright helps creators or other rightsholders control copying and other protected uses, supporting recognition and incentives while legal exceptions and licensing permit defined uses. Software can contain many separately owned components: code, images, documentation, datasets and fonts do not automatically share one permission. Downloading a project or paying for a copy does not necessarily transfer ownership or give permission to redistribute it.

WIPO explains software copyright as protection of expression, rather than ownership of an abstract idea, procedure or mathematical concept as such. Do not confuse copyright with a patent or a trademark. In many legal systems protection does not depend on registering the work, but precise ownership, term, exceptions and enforcement differ. For a real decision, check the applicable jurisdiction, contract and exact licence, and seek appropriate advice. Do not infer a universal “education exception” or that material visible online is public domain.

Attribution and permission are different. Acknowledging an image's creator is good practice and may be a condition, but credit alone does not authorise otherwise restricted copying. Conversely, a licence may permit use only if stated notices are retained. Keep an inventory of the component, source, version, rightsholder information, licence and relevant conditions. Missing metadata is a reason to investigate, not evidence that no rights exist. This repository links official Cambridge resources and writes its own questions rather than republishing protected paper/mark-scheme content.

## 4. Software licensing: rights are not a price tag

A software licence specifies permissions and conditions. Read the actual version and scope before choosing. “Free”, “open”, “commercial” and “trial” describe different dimensions and can overlap.

| Description | What to examine | Frequent misconception |
|---|---|---|
| Free software in the FSF sense | Freedoms to run, study/change, share copies and share changed versions; source needed for meaningful study/change | Free must mean zero price |
| Open source under OSI criteria | Source and permission to use, modify and redistribute under qualifying terms, without prohibited discrimination | Any visible source code is open source |
| Shareware | A trial/distribution model with terms that may require payment after time/use limits or for full features | A trial can be used indefinitely for any purpose |
| Commercial software | Software developed/distributed as a business activity; inspect its actual licence | Commercial must mean closed-source/proprietary |
| Freeware (informal term) | Often no monetary charge, but rights depend on the licence | No charge gives modification/redistribution rights |

The Free Software Foundation is an organisation, not a single licence name. The Open Source Initiative is also an organisation, not itself a software licence. FSF and OSI emphasise different framing, but many licences/software packages satisfy both sets of principles. Free/open-source software may be sold, used in businesses and supported commercially. A restriction to non-commercial users is not consistent with the unrestricted commercial-use aspect of these definitions. Do not reduce the distinction to price.

### Permissive and copyleft examples
The MIT licence is a permissive example: it grants broad use/modification/distribution permissions with conditions such as retaining required copyright/permission notices. It does not impose a general requirement to release every changed program's source. It is still a licence, not “no rules”. The GNU GPLv3 is a copyleft example intended to preserve recipients' freedoms when covered work is conveyed under its terms, including corresponding-source obligations in relevant distribution situations. Do not claim all open source is GPL, all free software is copyleft, or every private edit must be published. Licence compatibility, linking and distribution details require checking actual terms, not a five-line classroom classifier.

### Justifying a choice
A school wants students to inspect, alter and share a teaching tool. A suitable free/open-source licence can support that purpose; compare permissive flexibility with a goal of preserving freedoms downstream, retain notices and check dependencies. A clinic buys a supported proprietary package: a commercial arrangement may offer a service contract, but assess permissions, accessibility, data export, supplier dependence and ongoing cost. A temporary evaluation may use shareware only within its trial terms; it is not a safe assumption for permanent rollout.

A strong answer connects a requirement to an actual permission/condition and a tradeoff. “Choose open source because it is always free and secure” is weak: price, support and quality vary. “Choose commercial because it guarantees reliability” is also weak: support terms and evidence must be examined. In our Python lab, fictional option cards represent supplied facts; the code filters those facts only. It cannot interpret a real licence or certify compliance.

## 5. Artificial intelligence: purpose and applications

AI is a broad area of computing concerned with systems performing tasks associated with intelligent behaviour, such as recognising patterns, interpreting language or making recommendations. Some systems use explicit rules; machine-learning systems derive patterns from data. Training builds/adjusts a model; inference applies a model to new inputs. Producing fluent output is not the same as understanding, truth or accountability. A fixed arithmetic calculation alone is not a useful explanation of why a system is AI.

Applications include assisting medical-image review, language translation, route planning, recommendation, industrial fault prediction and generating text/images. Match inputs, outputs, benefit and risk: a maintenance model uses sensor readings to flag possible failures, which may reduce downtime but can miss faults or create false alarms. A diagnostic aid should support qualified clinical judgement, with validation and monitoring appropriate to the use, rather than being described as an infallible replacement for clinicians.

## 6. AI impacts: distinguish dimensions and distribution

### Social
AI may improve accessibility through speech tools and translation, but limited language coverage or inaccessible design can exclude users. Decisions based on unrepresentative data can disadvantage groups. Personal-data use can create privacy concerns; generated misinformation can damage trust. Safeguards include proportionate data collection, representative evaluation, accessible alternatives, meaningful explanation, human review and routes to challenge errors. Human oversight must be operational: name who can stop a harmful process and how a person can appeal, rather than adding “human in the loop” as a slogan.

A model selects 30 of 100 applicants in group A and 10 of 20 in group B. Selection rates are 0.30 and 0.50, a gap of 0.20 (20 percentage points). The figures are a prompt to investigate data quality, context, uncertainty, relevant outcomes and other fairness measures. They do not by themselves prove discrimination, legal compliance or a fair decision process. Matching one rate does not establish every form of fairness. Avoid inferring anything about real protected groups from this synthetic exercise.

### Economic
Automation can increase productivity, reduce some costs and create new tasks, services and jobs. It can also displace or change work, require retraining, concentrate power or create supplier dependence. Benefits and costs may fall on different people: the purchaser's saving is not automatically a benefit to a displaced worker. Evaluate transition support, realistic total cost, verification workload, maintenance and the option of retaining a non-automated route. Do not present a speculative job forecast as a fact.

### Environmental
Computing infrastructure uses energy and materials across development, training, inference, device manufacture and disposal. AI can also support environmental monitoring and more efficient operations. Net benefit depends on scale, use and lifecycle effects, not merely the presence of AI. A classroom electricity estimate is power in watts × operating hours × number of runs ÷ 1000, giving kWh. At a constant 250 W for two hours across four runs, energy is 2 kWh. This excludes cooling, networking, idle time, manufacture and local electricity generation; it is not a full carbon/water footprint. Changing demand or measuring a different system boundary changes the answer.

UNESCO's AI ethics recommendation provides a human-rights-centred framework including transparency, fairness, oversight and environmental considerations. It is a framework for reasoning, not a promise that one checkbox makes a system ethical. Avoid claiming a recommendation is automatically identical to enforceable law in every country.

## 7. An evidence-based recommendation

A town considers an AI appointment reminder assistant. Option A sends automatically to all records. Option B is a small staff-reviewed trial with opt-out, a phone alternative, minimal necessary data and error monitoring. Option C postpones use until accessibility and privacy questions are resolved. A justified response identifies the benefit (less missed care), affected people (including those without email), risks and uncertain evidence, and a condition for stopping/reviewing the trial. Reasonable recommendations may differ; unsupported absolutes do not earn the same credit as a reasoned tradeoff.

Use the labs as decision-support calculations: filter fictional permissions, identify missing attribution metadata, calculate synthetic selection rates, estimate limited energy use, and check whether a review plan contains evidence and an owner. None decides ethics or legal compliance. The professional remains responsible for examining context, consulting affected people, documenting uncertainty and revising a decision when evidence changes.

## Retrieval
1. Why does paying for a copy not imply ownership? Payment grants the rights in the contract/licence, not automatically every right in the work.
2. Why join a professional body if law already exists? Shared standards, learning, advice and accountability help with responsibilities and dilemmas that mere minimum compliance may not settle.
3. Can open-source software be commercial? Yes; purpose/rights and business activity are different dimensions.
4. Does a 20-percentage-point rate gap settle an ethical verdict? No; it identifies a question requiring context and further evidence.

Continue with practicals.md and quiz.md; teacher answers are public and must be removed from closed student handouts.
