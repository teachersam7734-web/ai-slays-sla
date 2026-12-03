# AI Slays SLA 2.1.0

A language-learning, teaching and research plugin based on *AI in L2 Education — A New Look*. It follows Intake → Profile → Route → Run → Prove → Log. Say **Hit it** for learner intake, **Hit it again** to update a goal, or **Teacher Hit it** for lesson planning. You can also start with a task such as **Help me practise a meeting handoff in English**.

| Where you want to use it | File in this bundle | Guide |
|---|---|---|
| ChatGPT native plugin | `install/ai-slays-sla-chatgpt-2.1.0.zip` | [ChatGPT install](INSTALL-CHATGPT.md) |
| ChatGPT Project or existing eligible Custom GPT | `chatgpt-fallback/` | [ChatGPT install](INSTALL-CHATGPT.md) |
| Claude Code | `install/ai-slays-sla-claude-code-2.1.0.zip` | [Claude install](INSTALL-CLAUDE.md) |
| Claude web or desktop with skill uploads | `install/ai-slays-sla-claude-web-skill-2.1.0.zip` | [Claude install](INSTALL-CLAUDE.md) |

Use the ZIP for the chosen host. The outer release bundle contains all packages, guides and source. If a chat asks for a full learner profile, you can skip it. The working card stays in the conversation by default. Use **/profile** to see it and **/export** to receive a copy.

## What is included

- One chief routes 23 upgraded prompts through 12 specialist modules. Practice starts with your attempt and ends with a fresh task or a visible pending status.
- Use **/ielts** for all four IELTS skills, from a foundation bridge to Band 9 preparation. Choose Academic or General Training when it changes the task. The guides include official scoring references and original advanced practice.
- The lexical and pragmatics references cover collocations, a sense-first thesaurus, synonyms and antonyms, connotation, stance, register, implicature and repair. Ask a direct usage question or try a fresh scenario after a guided attempt.
- Original formative assessments cover entry-level English and connected use. Six optional L1 contrast guides inform starting hypotheses. Other targets use language-appropriate examples and locally verified norms.
- Teacher and MA workflows provide original lesson sequences, feedback, assessment design and research support. References separate assisted performance, immediate independent work and delayed transfer.

## Rebuild and verify

Edit `source/catalog.json`, `source/engine.md`, `source/prompts/` or `source/refs/`. The builder renders hosts from that source. Python 3.9 or later and its standard library are sufficient.

```sh
python build.py
python validate.py
```

Rebuilt ZIPs are in `dist/`. See the [second QC report](QC-REPORT.md), [original audit](AUDIT-REPORT.md), [sources](SOURCES.md), [changelog](CHANGELOG.md), [license scope](LICENCE) and [known limits](KNOWN-LIMITS.md).
