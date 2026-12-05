"""Print facts about a repository as JSON, for writing an accurate README.

  python repo_facts.py path/to/repo
"""
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

SKIP = {".git", "node_modules", ".venv", "venv", "env", "__pycache__", "dist", "build", ".next", "target",
        ".idea", ".vscode", "vendor", ".pytest_cache", ".mypy_cache", "coverage"}
LANG = {".py": "Python", ".js": "JavaScript", ".jsx": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript",
        ".go": "Go", ".rs": "Rust", ".java": "Java", ".kt": "Kotlin", ".cs": "C#", ".cpp": "C++", ".cc": "C++",
        ".c": "C", ".h": "C/C++", ".rb": "Ruby", ".php": "PHP", ".swift": "Swift", ".dart": "Dart",
        ".html": "HTML", ".css": "CSS", ".scss": "CSS", ".vue": "Vue", ".svelte": "Svelte", ".sql": "SQL",
        ".sh": "Shell", ".ps1": "PowerShell", ".ipynb": "Jupyter"}
ENTRY = {"main.py", "app.py", "manage.py", "server.py", "__main__.py", "index.js", "server.js", "main.go",
         "main.rs", "Program.cs", "index.ts", "main.ts", "App.tsx", "App.jsx", "wsgi.py", "asgi.py"}
ENV_RE = re.compile(r"(?:os\.environ(?:\.get)?\[?\(?|getenv\(|process\.env\.|import\.meta\.env\.|env\(\")"
                    r"['\"]?([A-Z][A-Z0-9_]{2,})")


def walk(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith(".") or x in (".github",)]
        for f in files:
            yield Path(d) / f


def read(p, n=200_000):
    try:
        return p.read_text(encoding="utf-8", errors="ignore")[:n]
    except OSError:
        return ""


def main(root):
    root = Path(root)
    langs, entries, tests, envs, ci = Counter(), [], [], set(), []
    files = list(walk(root))
    for p in files:
        rel = p.relative_to(root).as_posix()
        if p.suffix in LANG:
            langs[LANG[p.suffix]] += 1
        if p.name in ENTRY:
            entries.append(rel)
        if re.search(r"(^|/)(tests?|__tests__|spec)/|(_test|\.test|\.spec|^test_)", rel):
            tests.append(rel)
        if rel.startswith(".github/workflows/") or p.name in (".gitlab-ci.yml", "Jenkinsfile"):
            ci.append(rel)
        if p.suffix in (".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rb", ".php", ".rs") and p.stat().st_size < 400_000:
            envs.update(ENV_RE.findall(read(p)))

    facts = {"name": root.resolve().name, "files": len(files), "languages": dict(langs.most_common(8)),
             "entry_points": sorted(entries)[:15], "tests": len(tests), "test_examples": tests[:5], "ci": ci}

    pkg = root / "package.json"
    if pkg.exists():
        try:
            j = json.loads(read(pkg))
            facts["node"] = {"name": j.get("name"), "scripts": j.get("scripts", {}),
                             "dependencies": sorted(j.get("dependencies", {}))[:40],
                             "devDependencies": sorted(j.get("devDependencies", {}))[:25],
                             "engines": j.get("engines"),
                             "manager": "pnpm" if (root / "pnpm-lock.yaml").exists() else
                             "yarn" if (root / "yarn.lock").exists() else
                             "bun" if (root / "bun.lockb").exists() else "npm"}
        except json.JSONDecodeError:
            facts["node"] = "package.json could not be parsed"
    py = {}
    for req in sorted(root.glob("**/requirements*.txt")):
        if not set(req.relative_to(root).parts) & SKIP:
            py[req.relative_to(root).as_posix()] = [l.strip() for l in read(req).splitlines()
                                                    if l.strip() and not l.startswith("#")][:40]
    if (root / "pyproject.toml").exists():
        t = read(root / "pyproject.toml")
        py["pyproject.toml"] = {"requires-python": (re.search(r'requires-python\s*=\s*"([^"]+)"', t) or [None, None])[1],
                                "scripts": re.findall(r'^\s*([\w-]+)\s*=\s*"[\w.]+:\w+"', t, re.M)[:10],
                                "tool": sorted(set(re.findall(r"^\[tool\.(\w+)", t, re.M)))}
    if py:
        facts["python"] = py
    for name in ("go.mod", "Cargo.toml", "pom.xml", "build.gradle", "Gemfile", "composer.json", "pubspec.yaml"):
        if (root / name).exists():
            facts.setdefault("other_manifests", []).append(name)
    mk = root / "Makefile"
    if mk.exists():
        facts["make_targets"] = re.findall(r"^([a-zA-Z][\w-]*):", read(mk), re.M)[:20]
    for f in (".env.example", ".env.sample", ".env.template", "backend/.env.example", "frontend/.env.example"):
        if (root / f).exists():
            envs.update(re.findall(r"^\s*([A-Z][A-Z0-9_]+)\s*=", read(root / f), re.M))
    facts["env_vars"] = sorted(envs)[:60]
    facts["docker"] = [p.relative_to(root).as_posix() for p in files
                       if p.name in ("Dockerfile", "docker-compose.yml", "docker-compose.yaml", "compose.yaml")]
    lic = next((p for p in root.iterdir() if p.name.upper().startswith(("LICENSE", "LICENCE", "COPYING"))), None)
    facts["license"] = read(lic, 300).strip().splitlines()[0] if lic else None
    readme = next((p for p in root.iterdir() if p.name.lower().startswith("readme")), None)
    facts["readme_headings"] = re.findall(r"^#{1,3} (.+)$", read(readme), re.M)[:30] if readme else None
    facts["top_level"] = sorted(p.name + ("/" if p.is_dir() else "") for p in root.iterdir()
                                if p.name not in SKIP and not p.name.startswith("."))
    print(json.dumps(facts, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
