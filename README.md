# README & portfolio generator

![cover](assets/cover.png)

Read any code repository and write a README that gets stars and makes it easy to run - accurate install/run commands taken from the real files, features, architecture diagram, screenshots plan and badges - plus a portfolio case study and LinkedIn/X launch post for it. Use when the user asks for a README, wants to document or show off a project, polish a GitHub profile, or turn a repo into a portfolio piece.

An agent skill in the open **SKILL.md** format. It works with Claude Code, Codex CLI, Cursor, Gemini CLI, VS Code Copilot and other agents that load skills.

## Install

**Claude Code** (personal skills folder):

```bash
git clone https://github.com/HunainDanish/repo-readme-portfolio.git ~/.claude/skills/repo-readme-portfolio
```

Windows (PowerShell):

```powershell
git clone https://github.com/HunainDanish/repo-readme-portfolio.git "$env:USERPROFILE\.claude\skills\repo-readme-portfolio"
```

Other agents: copy this folder into the agent's skills directory. Then just ask your agent for the task; it loads the skill when it fits.

Also on the Agensi marketplace: https://www.agensi.io/creators/hunain-danish

## What's inside

- `SKILL.md` - the instructions your agent follows
- `scripts/repo_facts.py` - helper script the skill runs

## Author

Hunain Danish - Full-stack & AI engineer. [LinkedIn](https://www.linkedin.com/in/hunaindanish) · [Portfolio](https://hunain-danish.vercel.app)

## License

MIT
