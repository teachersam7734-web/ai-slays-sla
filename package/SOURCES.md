# Sources and licences

Checked 3 December 2026. Studies, exam specifications and platform documentation are linked as references. This release includes original exercises and implementation text.

## Deck and research evidence

The [source register by slide](source/refs/deck/study-register.md) lists corrected claims, primary publisher links and recent research leads. The [evidence audit](AUDIT-REPORT.md) pairs each legacy claim with its disposition, including [UNVERIFIED] details. Among the recent studies are evidence on timing of reading support, delayed independent writing, pragmatics role-play, and differences between AI and human interaction. Scope each citation to the studied measure, comparison and time.

- Reading support after the reading phase in one EFL context. [Journal of Intelligence](https://doi.org/10.3390/jintelligence14090199)
- Guided ChatGPT and delayed independent argument writing in intact classes. [Frontiers in Artificial Intelligence](https://doi.org/10.3389/frai.2026.1869343)
- Distinct request and refusal outcomes after learner-AI and learner-peer interaction. [TESOL Quarterly](https://doi.org/10.1002/tesq.70010)
- Interlocutor differences in AI and human role-play. [Language Learning](https://doi.org/10.1111/lang.70040)
- Business English pragmatics practice with alternative comparators. [Computer Assisted Language Learning](https://doi.org/10.1080/09588221.2026.2684583)

The study register and audit provide summaries and bibliographic information. Rights to linked publications, figures and instruments remain under each source’s terms.

## Pedagogy, assessment and verification

- The Council of Europe CEFR Companion Volume (2020) provides the interpretive framework for communicative modes, mediation, phonological control and plurilingual practice. See also the original probes and scoring guidance in [original instruments](source/refs/assessment/original-instruments.md). [Council of Europe](https://book.coe.int/en/education-and-modern-languages/8150-common-european-framework-of-reference-for-languages-learning-teaching-assessment-companion-volume.html)
- The theory module uses original or author-published accounts of the four strands, noticing, task-based instruction, readiness and intelligibility. [Theory sources](source/refs/theory/sla-theories.md)
- WALS is a typological reference. It can inform a structural comparison. Actual learner evidence is required for an individual interpretation. [WALS Online](https://wals.info/)
- COCA is a corpus interface for contextual comparison under its access terms. The package uses a verification workflow and original examples. [COCA](https://www.english-corpora.org/coca/)
- Test specifications are linked by provider in the [exam reference](source/refs/exams/original-practice.md). Provider items and rubrics remain subject to provider rights. Exercises and criterion descriptions here were authored for this package.
- The [Band 9 roadmap](source/refs/exams/band-9-roadmap.md) uses official IELTS scoring, section specifications and the overall CEFR relationship. The [advanced practice bank](source/refs/exams/advanced-practice.md) and [parallel tasks](source/refs/exams/advanced-transfer.md) include original exercises and provisional feedback guidance. [IELTS scoring](https://ielts.org/take-a-test/your-results/ielts-scoring-in-detail) · [IELTS and the CEFR](https://ielts.org/organisations/ielts-for-organisations/compare-ielts/ielts-and-the-cefr)
- Additional lexical and pragmatics source links accompany the [collocations guide](source/refs/lexis/collocations.md), [thesaurus guide](source/refs/lexis/thesaurus-synonyms-antonyms.md), [interaction guide](source/refs/pragmatics/meaning-in-interaction.md) and [connotation guide](source/refs/pragmatics/connotation-and-stance.md).
- Privacy, fairness, and safe educational use are informed by current provider controls and UNESCO’s human-centered guidance. [UNESCO](https://www.unesco.org/en/articles/guidance-generative-ai-in-education-and-research) · [OpenAI data controls](https://help.openai.com/en/articles/7730893-data-controls-faq) · [Anthropic Privacy Center](https://privacy.claude.com/)

## GitHub and marketplace review

Stars are approximate observations from the review date. The decisions describe patterns considered or adapted in original language. Licensing applies to the candidate, and the repository terms govern any future code or data use.

| Candidate | Licence and activity | Idea considered or adapted | Exclusion |
|---|---|---|---|
| [Lang Tutor](https://github.com/hamsamilton/lang-tutor) | MIT, 22 stars and 17 commits | Short context-specific examples and a clear command namespace | Continuous correction during unrelated work |
| [Dinqe language tutor](https://github.com/dinqe/language-tutor) | MIT, 0 stars and 1 commit | Language-specific materials behind a common workflow | Automatic persistent workspace and unreviewed content packs |
| [Claude Tutor](https://github.com/TakeOff-Team/claude-tutor) | MIT, 0 stars | Ask for a learner attempt and a short teach-back | Generic course generator and imported prompt text |
| [ts-fsrs](https://github.com/open-spaced-repetition/ts-fsrs) | MIT, 897 stars, Nov 2026 activity | Separate a review event, learner response and next due date | Solver, bindings, trained parameters and stored review history |
| [CMU Pronouncing Dictionary](https://github.com/cmusphinx/cmudict) | Permissive CMU licence with acknowledgment and notice conditions, 837 stars and 85 commits | Look up lexical stress for a named English variety when appropriate | Corpus copies, accent conformity and inference about a speaker from a word list |
| [cefrpy](https://pypi.org/project/cefrpy/) | MIT package, v1.0.3 released 4 August 2026. Data dependencies carry separate terms. | Word or gloss difficulty as a candidate material-selection signal | Runtime dependency and assigning a CEFR level from lexical signals |
| [Skill Me open catalog](https://github.com/SkillMedev/skills) | MIT, 28 stars and 7 commits | Measurable objective and timed practice before a short independent check | Fixed sequence for every class and catalog prompt text |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | MIT repository, 27.9k stars | Describe expected and disallowed behavior for concrete regression inputs | External provider execution and generic red-team suite |
| [Anthropic Skills](https://github.com/anthropics/skills) | Per-skill licensing, 203.7k stars and 65 commits | Progressive disclosure using packaged references | Samples with restrictive terms and third-party bundled files |

Marketplace discovery included public Claude skill listings and the Skill Me catalog. The two official directories informed installation options. The underlying repo and licence governed each integration decision. [Claude skill listings](https://claudemarketplaces.com/) · [Skill Me catalog](https://skillme.dev/) · [Claude marketplace](https://claude.com/plugins) · [ChatGPT plugins](https://chatgpt.com/plugins)

## Platform contracts

- Claude Code manifest, agent and hook documentation checked 3 December 2026. The release includes native command and agent files, plus a static `SessionStart` hook. Claude's hosted skill release follows the official enclosing-folder ZIP format. [Manifest](https://code.claude.com/docs/en/plugins/manifest-reference) · [Agents](https://code.claude.com/docs/en/sub-agents) · [Hooks](https://code.claude.com/docs/en/hooks) · [Custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- The primary ChatGPT release uses portable Agent Plugins manifest schema **1.0.0**. OpenAI’s guides define upload and discovery. [Schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) · [Packaging](https://developers.openai.com/plugins/build/plugins) · [Deployment](https://developers.openai.com/plugins/deploy/submission)
- Projects accept project-level instructions and files. Custom GPT availability depends on current permissions and migration. GPT Actions and OpenAI Apps can provide tool connections. This skills-only release uses built-in conversation behavior and knowledge. [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [GPT editing](https://help.openai.com/en/articles/8554397-creating-a-gpt) · [Migration](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) · [MCP apps](https://developers.openai.com/plugins/build/app-quickstart)
