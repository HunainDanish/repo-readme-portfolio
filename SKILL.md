---
name: repo-readme-portfolio
description: Read any code repository and write a README that gets stars and makes it easy to run - accurate install/run commands taken from the real files, features, architecture diagram, screenshots plan and badges - plus a portfolio case study and LinkedIn/X launch post for it. Use when the user asks for a README, wants to document or show off a project, polish a GitHub profile, or turn a repo into a portfolio piece.
---

# README & portfolio generator

Most READMEs are either empty or full of commands that don't work. This skill reads the actual repository,
writes a README a stranger can follow in five minutes, and turns the project into a portfolio piece.

**Every command and claim must come from the repo.** Never invent features, test results, users, stars,
benchmarks or a licence. If something is unknown, write a `TODO:` the user fills in.

## 1. Scan the repo

Run `python scripts/repo_facts.py <repo-path>` - it prints, as JSON: languages by file count, package
managers and dependencies (package.json, requirements.txt, pyproject.toml, go.mod, Cargo.toml, pom.xml,
Gemfile, composer.json), scripts (npm scripts, Makefile targets), entry points, env variables used
(from `.env.example` and code), Dockerfile/compose, tests and CI, licence, and the existing README headings.
Then read the main entry files yourself to understand what the project actually does.

## 2. Write README.md

Order (skip sections that don't apply, never pad):
1. **Name + one-line pitch** (what it does and for whom) and 3-5 honest badges (language, licence, CI if it exists).
2. **Demo**: screenshot/GIF placeholders with exact instructions for what to capture, or a live link if one exists.
3. **Features**: 4-8 bullets, each something the code really does.
4. **Quick start**: prerequisites with versions → clone → install → configure env (table of every variable,
   required or not, example value, never real secrets) → run → open URL. Commands copied from the real
   scripts. Windows notes where commands differ.
5. **How it works**: a short Mermaid diagram of the main components/data flow and 3-6 lines of explanation.
6. **Project structure**: tree of the top two levels with one-line comments.
7. **Testing**, **Deployment** (only if the repo supports them), **Roadmap** (from TODOs/issues),
   **Contributing**, **Licence** (only the real one; if none, tell the user and suggest MIT/Apache-2.0).
8. **Author** with the user's links.

Verify: every command matches a script/file that exists; every env var appears in the code; links resolve
to files in the repo. Show the user a diff if a README already exists, and keep anything still true.

## 3. Portfolio pack (if asked, or offer it)

- **Case study** (≤ 300 words): problem → what was built → stack and why → hardest part and how it was
  solved → result (only real numbers) → what's next.
- **GitHub "About"** text (≤ 350 chars) and 5-8 repository topics.
- **Launch post** for LinkedIn and one for X: hook line, what it does, one technical insight, link, ≤ 3 hashtags.
- **Pinned-repo order** suggestion for the user's GitHub profile.

Save as `README.md` (or `README.new.md` if the user wants to compare) and `PORTFOLIO.md`.
