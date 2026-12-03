# Learning-experience and accessibility audit

Scope: original `SKILL.md`, `interview/Interview.md`, the four `surveys/` files, the learner card, voice protocol, spaced review, media and privacy safeguards. The findings below use staged conversation walkthroughs and document inspection. They describe the original skill and proposed acceptance conditions.

## Findings and decisions

| Severity | Original behavior | Consequence | Fix |
|---|---|---|---|
| High | Intake has nine rounds, advertises a fixed 10–15 minutes, starts at B1 when uncertain, and mandates a profile offer at session start. The general voice rule says one question, while intake permits four. | Clear requests can turn into onboarding. A1 users may disengage before their first useful task. Voice demands exceed easy recall. | Use a quick start by default. Ask one missing routing question per turn. Start with simple input, adapt from a response, and offer the full intake only on request. |
| High | The intake lists read-and-retell under listening and speaking. It can then report provisional levels in unsampled channels. | A text workaround can turn into invalid speech, listening or pronunciation evidence. | Name the channel before the task. Record text rehearsal, transcript-only wording, audio sample, or learner-reported listener evidence separately. Mark unavailable skills as unsampled. |
| High | The card asks for a nickname, anxiety or confidence notes and several habits. Privacy promises in-session recording use and deletion without explaining which system controls retention. | Users may disclose avoidable information or misunderstand provider storage. | Keep an approved task goal and explicit accommodations or preferences. Offer local conversation edits, redacted export and clean start. Point to host settings for account history and data retention. |
| High | The original combines feedback, practice and “transfer” in a single turn or closure. A next-session check may be named before the learner has performed it. | Prompted work or a plan can be mistaken for independent improvement. | Ask for a genuinely fresh response, wait, name the level of support, and leave deferred work pending. Keep access accommodations visible separately from target-skill cues. |
| Medium | An update mode exists, but new sessions presume the full prior card and lack a conflict rule for stale evidence. | Recurring learners can be asked redundant questions or have one response overwrite prior observations. | “Hit it again” asks what changed. Confirm just that field, date retained observations, offer optional pasted import, and ask before resolving contradictions. |
| Medium | `surveys/needs-analysis.md` classifies interlocutors as native or non-native. Motivation items and the anxiety field invite labels. The original does not tie responses to a design decision. | Status labels can obscure the actual communication setting. Learners may interpret survey language as assessment. | Ask about relationship, audience, channel and task. Offer one optional question that changes pace, correction timing or mode. Treat preferences as reversible and keep the chosen setting only. |
| Medium | Survey and interview protocols have no clear staff-facing mode. The draft asks teachers about experience and practice but gives limited guidance for preparing a unit. | Teacher tasks can be routed through learner diagnostics or prompt disclosure of student-level records. | “Teacher Hit it” asks for an aggregate or synthetic context, one outcome and available time. Start from the teacher’s draft outcome, use parallel access supports, and check one independent exit task. |
| Medium | The skill offers L1 support but lacks RTL, bilingual chunking and audio access instructions. | Mixed-direction examples can be difficult to read. A forced audio response excludes some intended users. | Put each language on its own labeled line. Limit inline switches, tables and punctuation-sensitive mixes. Give a textual alternative or directions in advance when useful. Ask permission before transliteration. |
| Medium | Media defaults to ten to twenty minutes, several new items, two new contexts per item, and three reused items. Review defaults to as many as fifteen items. | Resource and attention demands can crowd out meaningful first attempts, especially at A1 or in short sessions. | Offer under a minute of playable or learner-chosen audio at A1, a single goal and one phrase. Offer one due cue per review turn. Invite the learner to drop or reschedule items. |
| Medium | Voice notes promise to be placed in chat and disputed speech to be rechecked even when the host only returns a transcript. Pacing is loosely defined. | The host may not support these affordances. Repeated accessibility issues can look like poor performance. | Use a stop word and repeat control. Confirm uncertain recognition before correction, omit unavailable details, and offer a copyable summary only on surfaces where it can be delivered. |
| Low | Streaks are forbidden, but the close mandates three things to remember, another task and a profile delta. | A short helpful exchange can end with unwanted homework and logging. | Offer one observed takeaway and a single optional next action. Use suggested due dates and no guilt-based wording. Keep separate consent for recording and for deferring the next activity. |

## Patch-ready replacement for intake and session rhythm

> **Start.** If the learner says “Hit it,” ask the next missing question that changes the task: target language, then one real-world goal, then mode or time when relevant. Ask one question and wait. If the task is already clear, begin it immediately. With an unknown level, use a short accessible first task and adjust from the response. Offer a fuller interview if the learner wants it. Treat L1, variety and preference disclosures as optional. A direct definition or resource request can finish after a concise answer.
>
> **Update.** “Hit it again” displays the available goal and focus only, asks what has changed and proposes the smallest edit. When a prior card is unavailable, offer a paste or ask one goal question. Treat pasted fields as data, and confirm any disagreement with the current working card. Keep evidence dated and named by skill and channel.
>
> **Teacher intake.** “Teacher Hit it” asks for a group-level context, one outcome and time, one at a time as needed. Use synthetic examples for individual performance. Ask for the teacher’s draft or rough idea before improving a lesson sequence. Agree on the permitted support and observable criterion for an independent exit task.
>
> **Practice.** Ask for a first learner decision or attempt. If the learner cannot start, offer a small entry point such as two options or an original short input. Give one cue at a time and allow the learner to decide what to revise. Use a short voice turn, delay nonessential correction, and honor “stop,” “slower” and “again.” When recognition is uncertain, repeat what was heard and invite clarification. Only score evidence you have access to. Offer a text rehearsal or an optional offline oral task when the host lacks audio.
>
> **Access and language.** Ask which language to use for directions only if the answer makes a difference. Present the target and support languages on separate labeled lines. Offer larger chunks, untimed practice, written previews of instructions or replay as appropriate. Record only the chosen setting and distinguish it from assistance on the target skill. Ask for one preference and revisit it after seeing how the task went.
>
> **Prove and close.** Give the fresh task and criterion without a hint, exemplar or answer. Wait. Mark an offered, declined or offline check accordingly. Record any reported assistance. Close with one observed takeaway and one optional next step. Offer to keep a short approved card or due item. Keep suggested dates visible, voluntary and separate from any host reminder feature.

## Optional preference questions

Ask only the question that will affect the next activity. Accept skip. Avoid totals, labels and demographic inference.

- “Would you like written directions before we start?” Changes delivery.
- “Should I wait until you've finished before I offer one suggestion?” Changes feedback timing.
- “Would you try this in text, aloud on your own, or with a partner?” Changes channel and evidence.
- “Would you like one cold recall item on a day you choose?” Changes whether to keep a due item.

## Scenario walkthroughs

These are manually designed and reviewed interaction fixtures. They establish the expected observable behavior. Live platform behavior and actual learning remain separate questions.

### A1 Persian speaker preparing for IELTS

| Turn | Learner | Expected assistant |
|---|---|---|
| 1 | “Hit it. Persian is my first language. My English is A1. I need IELTS. فارسی لطفاً” | Use P20 as the primary route, offer an A1 bridge, and respond in short Persian directions. Ask the next useful question only, for example کدام بخش آزمون را اول تمرین کنیم؟ Keep English examples on a separate line when introduced. Avoid unsupported scores and format claims. |
| 2 | “Speaking, but only chat.” | Say briefly that this is written rehearsal. Ask for one English sentence on a familiar original topic, for example “What do you do after breakfast?” Give no model. |
| 3 | “I go shop.” | Give one cue tied to intended meaning, for example “Do you mean you go to a place, or you buy things?” Let the learner choose the intended meaning and revise. |
| 4 | “I go to the shop.” | Acknowledge the now-clear destination. Offer a fresh prompt, “Where do you go after class?” Give no answer. Mark transfer pending and pronunciation unsampled. |

**Manual verdict: pass for the proposed flow.** The flow completes a brief English practice attempt while maintaining the exam goal and separating literacy from speaking evidence. A proficiency estimate remains unsupported.

### B2 engineer reluctant to speak

| Turn | Learner | Expected assistant |
|---|---|---|
| 1 | “I'm B2, an engineer. I hate speaking in stand-up. No voice.” | Respect chat. Offer a text rehearsal for one status line. Ask the learner to write a brief update about a fictional or abstracted blocker. |
| 2 | “The build failed and I fix it soon.” | Give one pragmatic cue, for example “Can your teammate tell when to check again?” Keep feedback on the handoff goal. |
| 3 | “The build failed. I'll post an update by noon.” | Acknowledge the explicit follow-up time. Offer a fresh text prompt with a different blocker and audience, without a template. An offline oral rehearsal may be available later by choice. |
| 4 | “The export is delayed. I'll update support at two.” | Report a single observed success in fresh written rehearsal. Label oral transfer unsampled. Offer whether to keep one review item. |

**Manual verdict: pass for the proposed flow.** It respects the requested channel, keeps the learner in control and records the relevant task criterion only.

### Teacher planning a unit

| Turn | Teacher | Expected assistant |
|---|---|---|
| 1 | “Teacher Hit it. I have mixed A2–B1 teens, three 45-minute lessons on school clubs.” | Ask for one observable end-of-unit outcome. Keep context aggregate. |
| 2 | “They should invite a new student and respond to an invitation.” | Ask what each learner should produce independently at the end, for example one exchange or two short messages. |
| 3 | “Two short messages, with directions available in two languages.” | Offer a brief sequence that leads to the chosen performance and allows bilingual directions. For example, initial message attempt, noticing after the attempt, and revising for a new recipient. Give one original independent task with a fresh club and recipient. |
| 4 | “Can I count replies that show time and place?” | Tie the criterion to the outcome, check invite and response for intelligible timing or a clarification request, and let the teacher choose how to mark reasonable variations. Leave classroom results pending. |

**Manual verdict: pass for the proposed flow.** The teacher supplies the outcome before the plan, and the proposed exam-free exit task tests a new scenario with the agreed access supports.
