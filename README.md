![AI Slays SLA — a learner-first language pipeline](assets/banner.jpg)

# AI Slays SLA

Language practice, IELTS preparation through Band 9, lesson planning, and applied-linguistics research for Claude and ChatGPT. Start with **Hit it**, **Teacher Hit it**, or a specific goal. The tutor asks for your first attempt, offers one useful cue, then gives you a fresh task to try without help.

[Download the complete 2.1.0 bundle](downloads/AI-Slays-SLA-Plugin-2.1.0.zip) · [Changelog](package/CHANGELOG.md) · [Quality review](package/QC-REPORT.md)

## Install

### Claude Code

In a Claude Code session, add the GitHub marketplace and install the Claude plugin.

```text
/plugin marketplace add https://github.com/teachersam7734-web/ai-slays-sla.git
/plugin install ai-slays-sla@ai-slays-sla-marketplace
```

Reload plugins if prompted. Try `/ai-slays-sla:hit-it` or `/ai-slays-sla:ielts`. For Claude web, use **Customize → Skills → Upload a skill** with the [Claude web skill ZIP](downloads/ai-slays-sla-claude-web-skill-2.1.0.zip). [Claude install guide](package/INSTALL-CLAUDE.md)

### ChatGPT desktop

Use the Codex CLI to register this GitHub marketplace.

```sh
codex plugin marketplace add teachersam7734-web/ai-slays-sla
```

In ChatGPT desktop Work mode or Codex, open **Plugins**, select **AI Slays SLA Marketplace**, and install **AI Slays SLA**. Restart the app if the source has just been added. [OpenAI desktop marketplace documentation](https://developers.openai.com/plugins/build/plugins#build-your-own-curated-plugin-list)

### ChatGPT workspace

Eligible workspace admins can open **Admin → Plugins → Add → Import marketplace**, paste `https://github.com/teachersam7734-web/ai-slays-sla` as the source, leave **Path** blank, and authorize GitHub when prompted. After import, make **AI Slays SLA** available to the desired workspace roles. You can also upload the [ChatGPT plugin ZIP](downloads/ai-slays-sla-chatgpt-2.1.0.zip). The full bundle includes instructions and knowledge for a private ChatGPT Project. [OpenAI GitHub import guide](https://learn.chatgpt.com/docs/enterprise/plugin-management) · [ChatGPT install guide](package/INSTALL-CHATGPT.md)

## Watch the pipeline

![An amber light moves through Intake, Profile, Route, Run, Prove and Log. The Chief selects a skill and may call a specialist before the learner tries a new task independently.](assets/pipeline.gif)

[Static pipeline poster](assets/pipeline-poster.jpg) · [Editable HyperFrames Studio project](motion/pipeline/README.md)

| Stage | What happens |
|---|---|
| **Intake** | Give the tutor a goal, or ask directly for one exercise. |
| **Profile** | Confirm a small, editable profile if it helps the task. |
| **Route** | The Chief chooses among 12 skills and 23 prompt workflows. |
| **Run** | Attempt the task and get one cue. A specialist can help with diagnosis, role-play or feedback. |
| **Prove** | Try a fresh task with the answers and hints withheld. |
| **Log** | Review the evidence, choose a next step, or copy your profile and log. |

Claude Code can delegate to native agents. The ChatGPT and Claude web editions apply the specialist procedures in the conversation.

## Try it

- **IELTS** — “Give me a Band 9 stretch task for Academic Writing Task 1. Hold the model answer.” The original practice covers all four skills for Academic and General Training. [IELTS roadmap](package/source/refs/exams/band-9-roadmap.md)
- **Lexical precision** — “Compare *raise a concern*, *make a complaint* and *lodge an objection* in a workplace.” [Collocations](package/source/refs/lexis/collocations.md) · [Thesaurus](package/source/refs/lexis/thesaurus-synonyms-antonyms.md)
- **Pragmatics** — “A teammate called my timeline ‘ambitious.’ Help me ask what they meant.” [Meaning in interaction](package/source/refs/pragmatics/meaning-in-interaction.md)

The IELTS activities are formative practice. The working profile stays in the conversation by default, and review dates are learner-controlled. [Known limits](package/KNOWN-LIMITS.md)

## Source and verification

`package/source/` is shared by the two marketplaces. Run `python -B scripts/sync-marketplace.py` to regenerate the platform directories and downloads, or add `--check` to verify them. [Source audit](package/AUDIT-REPORT.md) · [Sources](package/SOURCES.md) · [Licence](package/LICENCE)
