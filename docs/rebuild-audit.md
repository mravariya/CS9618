# Rebuild audit — 21 December 2026

## Starting point
Repository: https://github.com/mravariya/CS9618, public, default branch main. An existing authenticated mravariya browser session was already available; no password or authenticator code was needed. Visibility is not changed by this rebuild. Profile work/pins are outside its scope.

The original tree contained 303 files, 20 unit folders, Markdown/module generators and Manim plans. Reviewed the root README, syllabus overview, scheme-of-work overview, Topic 1 README and detailed 1.1 notes, samples of multimedia/network notes, reference inventory and MIT license. The 1.1 discussion had useful place-value scaffolding, fixed-width reasoning and misconceptions; those pedagogic approaches are reused in newly authored explanations. Generic repeated prompts in later modules did not establish classroom readiness. The old syllabus overview described version 2 and omitted AO3 from its short objective list. The replacement assessment guide uses the current official paper overview rather than carrying that summary forward.

## Current tree policy
The rebuild replaces units/, tools/, docs/, resources/ and syllabus/ with a small, explicit canonical teaching tree, preserving LICENSE, .gitignore and existing .github metadata. Superseded generators and Manim dependencies are removed so they cannot regenerate stale content. Official Cambridge PDFs are removed from the current tree and replaced by official links. This is not a Git history rewrite: earlier commits can still contain those files. All new questions, rubrics and explanations are original, not copied Cambridge material.

## Official evidence
- [9618 qualification page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) linked the 2027–2029 syllabus and update.
- [Syllabus PDF](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf): version 3, examinations 2027/2028/2029; paper mapping checked.
- [Update notice](https://www.cambridgeinternational.org/Images/747147-2027-2029-syllabus-update.pdf): version 3 published October 2026.
- [Public past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/): 2024 component materials and 2021 specimens observed.
- Teacher schemes of work are identified as Hub resources; a specifically 2027-aligned scheme behind the school login has not been inspected. The suggested lesson plan here is local and original.

## Validation scope
The rebuild workflow compiles Python and runs tools/validate.py before committing its generated content: 20 topic README checks, required Topic 1 files, all local Markdown destinations, 36 slide sections, no external slide scripts and reference-unit tests. Manual browser preview is recorded in the task handoff after deployment. Automated checks do not certify Cambridge endorsement, official grade boundaries, future link uptime or completeness of skeleton topics.

## Deliberate stopping boundary
Complete: Topic 1, sections 1.1–1.3. Skeleton-only: Topics 2–20. Next: Topic 2, section 2.1. Do not label the full course complete until all folders pass the same completion gate.
