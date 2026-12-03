# Install in Claude

Documentation checked 3 December 2026. Claude Code uses the current `.claude-plugin/plugin.json` layout. Claude web uses a skill ZIP with a single enclosing folder. [Claude Code manifest](https://code.claude.com/docs/en/plugins/manifest-reference) · [Claude custom skill format](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## Claude Code

1. Extract `ai-slays-sla-claude-code-2.1.0.zip` to an empty folder named `ai-slays-sla`.
2. Start Claude Code from a working directory with the extracted plugin path.

   ```sh
   claude --plugin-dir "/absolute/path/to/ai-slays-sla"
   ```

3. Start with `/ai-slays-sla:hit-it`, `/ai-slays-sla:ielts`, `/ai-slays-sla:teacher` or natural language. Once the plugin is active, check the available commands under the `ai-slays-sla:` namespace.

The package provides native command Markdown, specialist agents and a `SessionStart` hook. The hook adds a static reminder about the learner-confirmed card. The Chief applies four task-aware gates at session start, before feedback, at session close and when a safety boundary comes up. The close gate can propose a review date and no daemon runs. The plugin works in text with offline transfer and human listening options. [Claude Code plugin quickstart](https://code.claude.com/docs/en/plugins) · [Claude Code hooks](https://code.claude.com/docs/en/hooks)

## Claude web or desktop

1. Open **Customize → Skills → Add → Create skill → Upload a skill** on an account with skill uploads available.
2. Upload `ai-slays-sla-claude-web-skill-2.1.0.zip` and enable the skill.
3. Say **Hit it** in a new conversation. For detailed practice, ask for a module or state a clear goal.

This ZIP contains the Chief skill and its routed references. Use typed shortcuts as messages. The Chief handles specialist decisions and teaching gates within the conversation. Audio feedback depends on the active surface's evidence access. [Claude skill upload](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
