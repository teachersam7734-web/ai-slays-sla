# Install in ChatGPT

Documentation checked 3 December 2026. The native ZIP uses Agent Plugins schema 1.0.0 and fixed `skills/` discovery. It contains workflow skills without an MCP server, authentication or external storage. [OpenAI packaging](https://developers.openai.com/plugins/build/plugins) · [ChatGPT plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

## Native plugin

1. In ChatGPT on the web, select the intended workspace. In the Admin console open **Plugins → Add → Upload plugin** when your role has access.
2. Select `ai-slays-sla-chatgpt-2.1.0.zip`. The plugin manifest is at the ZIP root.
3. Use the plugin in a new chat through the composer when available. Start with **Hit it**. Type **/profile** after confirming a goal and check that the card contains only the agreed fields.

For private setup without administrator upload, use a Project. A desktop developer working with an authorized local marketplace can use the unpacked portable plugin and the official marketplace configuration. Public directory publishing is a separate workflow through the dashboard. [Workspace upload](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Plugin submission](https://developers.openai.com/plugins/deploy/submission)

## Project fallback

1. Create a private Project. In its settings paste `chatgpt-fallback/INSTRUCTIONS.md` as project instructions.
2. Upload the Markdown files in `chatgpt-fallback/knowledge/`, up to the plan's Project file limit. If uploads are limited, add only the groups you need. The instructions still provide the main workflow.
3. Start a new project chat. Say **Hit it** or ask for one practice task. Use the Project's memory settings as desired, and explicitly paste a redacted card when you want its details carried over. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

## Existing Custom GPT fallback

Where your account still supports editing a GPT, use `GPT-CONFIGURATION.json` for name, description and conversation starters. Paste `INSTRUCTIONS.md` into Instructions. Upload the knowledge Markdown files individually and check a request in Preview. Enable web search if available for primary-source verification. The JSON is a field reference. The same files also work with the Project fallback. [GPT editor](https://help.openai.com/en/articles/8554397-creating-a-gpt) · [Custom GPT migration](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)

Type commands as messages, including **/ielts Academic Writing Task 2, Band 9 practice**. Specialists are delegated by workflow or used inline and the four teaching gates run through the skills. Audio and tool support vary by surface. With transcript-only access, the tutor reports wording evidence and leaves pronunciation unsampled. [ChatGPT Voice FAQ](https://help.openai.com/en/articles/8400625-voice-mode-faq)
