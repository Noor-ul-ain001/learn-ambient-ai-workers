#!/usr/bin/env python3
"""The work-checker skill's code half for Build Serverless Ambient AI Workers
(The AI-Native Founders Academy Part II): a fixed, rule-based check of one
step folder of a learner's fork.

There is no AI inside it, so the same folder always gives the same report.
It never changes a file except the report you ask it to save with --save.
Python standard library only. It runs git and, with --run, npm, when they
are installed.

Run it from the root of the learner's fork, for example:

    python3 scripts/check.py stepcheck step-06-triggers-once-per-event --run --save step-06-triggers-once-per-event/step-check.md

(Use the path to this file wherever the skill is installed.)

Commands (see references/commands.md for each one in full):

    stepcheck  before you commit a step: the files and run evidence its checklist
               names, the eval suites it names, NOTES.md, the design call committed
               before the code, secrets, git hygiene, the bootcamp's stack, tenancy
               and rails, (with --run) the typecheck, the tests, the evals from
               recorded answers and the architecture check, and (with --live)
               whether the deployed Workers answer and the worker's MCP endpoint
               refuses a caller who hasn't signed in
    secrets    look for keys, tokens, passwords and connection strings in a folder
    rules      only the stack, tenancy and safety rules, for one step folder
    selftest   build a tiny fork with planted mistakes and show each is caught
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile

TOOL = "the work-checker skill (scripts/check.py)"
MILESTONE_STEPS = {4, 9, 15, 19}   # steps that end a milestone and need a defence video
BUILD_STEPS = range(1, 20)          # steps 1 to 19 build the ambient worker
PREFIX = "ambient-step"             # deployed Workers are ambient-step-NN-<part>
SKIP_DIRS = {"node_modules", ".git", ".wrangler", ".cloudflare", "dist", ".vite", "coverage", ".turbo", "traces"}
TEXT_EXT = {".ts", ".tsx", ".js", ".mjs", ".cjs", ".json", ".jsonc", ".toml", ".md", ".sql", ".yaml", ".yml", ".env", ".txt", ".sh", ".html", ".css"}

# ---------- the report ----------

class Report:
    def __init__(self, title, read):
        self.title, self.read, self.lines, self.flags = title, read, [], []
    def add(self, line=""): self.lines.append(line)
    def flag(self, text): self.flags.append(text)
    def text(self):
        out = [f"# Checker report: {self.title}", "",
               f"Made by {TOOL}. No AI: the same files always give the same report. Saved unedited; to change it, run the check again.", "",
               "**Read:** " + "; ".join(self.read), ""]
        out += [f"## Exceptions to look into ({len(self.flags)})", ""]
        out += [f"- [ ] {f}" for f in self.flags] if self.flags else ["None found. That means these rules hold, not that the step is right: the review and your own checks still decide."]
        out += ["", "## What the code checked", ""] + self.lines + [""]
        body = "\n".join(out)
        return body + "\n" + SEAL + seal(body) + "\n"

SEAL = "Seal (lets `stepcheck` confirm this report is unedited): "
def seal(body):
    return hashlib.sha256(body.strip().encode("utf-8")).hexdigest()[:16]

def sealed_ok(text):
    """True if a saved report still matches its seal, None if it has no seal."""
    i = text.rfind(SEAL)
    if i < 0: return None
    return text[i + len(SEAL):i + len(SEAL) + 16] == seal(text[:i])

def finish(rep, save):
    t = rep.text()
    print(t)
    if save:
        os.makedirs(os.path.dirname(save) or ".", exist_ok=True)
        open(save, "w", encoding="utf-8").write(t)
        print(f"\nSaved to {save}")

# ---------- helpers ----------

def step_number(step):
    m = re.search(r"step-(\d\d)-", os.path.basename(step.rstrip("/")) + "-")
    if not m: sys.exit(f"{step} isn't a step folder (step-NN-name). Run from the root of your fork.")
    return int(m.group(1))

def braced(t, i):
    """The text of the {...} block that opens at t[i], or the next 1,500 characters if it never closes."""
    depth = 0
    for j in range(i, min(len(t), i + 20000)):
        if t[j] == "{": depth += 1
        elif t[j] == "}":
            depth -= 1
            if depth == 0: return t[i:j + 1]
    return t[i:i + 1500]

def fork_root(start):
    """The fork's root: the nearest folder at or above start that holds SUBMITTING.md and step folders."""
    d = os.path.abspath(start)
    while True:
        if os.path.exists(os.path.join(d, "SUBMITTING.md")) and glob.glob(os.path.join(d, "step-00-*")): return d
        up = os.path.dirname(d)
        if up == d: return None
        d = up

def resolve(step):
    """Lets "step 7" or "7" stand for the step folder."""
    if os.path.isdir(step): return step.rstrip("/")
    m = re.fullmatch(r"(?:step\s*)?0*(\d{1,2})", step.strip().lower())
    if m:
        hits = [h for h in sorted(glob.glob(f"step-{int(m.group(1)):02d}-*")) if os.path.isdir(h)]
        if hits: return hits[0]
    sys.exit(f"Can't find the step folder for '{step}'. Run from the root of your fork, for example: stepcheck step-06-triggers-once-per-event")

def git(*args):
    try:
        r = subprocess.run(["git", *args], capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""

def walk(folder):
    """Every file under folder, skipping installed and built folders."""
    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            yield os.path.join(root, f)

def read(p):
    try: return open(p, encoding="utf-8", errors="replace").read()
    except OSError: return ""

def code_files(folder):
    return [p for p in walk(folder) if os.path.splitext(p)[1] in (".ts", ".tsx", ".js", ".mjs")]

def is_test(p):
    return bool(re.search(r"(\.test\.|\.spec\.|/tests?/|/evals?/|/__tests__/)", p))

def source_files(step):
    """The worker's own code in the step, without tests, evals, fixtures, benchmarks and local scripts."""
    out = []
    for p in code_files(step):
        rel = os.path.relpath(p, step).replace(os.sep, "/")
        if is_test(p) or re.match(r"(scripts|fixtures|benchmarks|evals)/", rel) or rel.endswith((".config.ts", ".config.js")) or rel.endswith(".d.ts"): continue
        out.append(p)
    return out

def test_files(step):
    return [p for p in code_files(step) if re.search(r"(\.test\.|\.spec\.|/tests?/)", p)]

def package_jsons(step):
    return [p for p in walk(step) if os.path.basename(p) == "package.json"]

def strip_comments(t):
    """Blank out // and /* */ comments, keeping line numbers, so a comment that names McpAgent isn't a use of it."""
    t = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), t, flags=re.S)
    return re.sub(r"(?m)(^|[^:'\"])//[^\n]*", r"\1", t)

def ln(text, i):
    return text.count("\n", 0, i) + 1

# ---------- secrets ----------

SECRET_PATTERNS = [
    ("an Anthropic API key", r"sk-ant-[A-Za-z0-9_\-]{20,}"),
    ("an OpenAI API key", r"sk-(?:proj-)?[A-Za-z0-9]{32,}"),
    ("a Stripe secret key", r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"),
    ("a Stripe webhook secret", r"\bwhsec_[A-Za-z0-9]{16,}"),
    ("a Postgres connection string with a password", r"postgres(?:ql)?://[^\s:/@'\"]+:[^\s@'\"]{6,}@[^\s'\"]+"),
    ("a GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    ("a private key", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ("a Cloudflare API token", r"(?i)cloudflare_api_token\s*[=:]\s*['\"]?[A-Za-z0-9_\-]{30,}"),
    ("a secret assigned in code or config", r"(?i)\b(?:BETTER_AUTH_SECRET|STRIPE_SECRET_KEY|STRIPE_WEBHOOK_SECRET|ANTHROPIC_API_KEY|OPENAI_API_KEY|WEBHOOK_SECRET|CONFIRM_SECRET|HMAC_SECRET|[A-Z_]*SIGNING_KEY)\s*[=:]\s*['\"]?(?!\$\{|<|your|change|placeholder|xxx|\.\.\.|replace|example|test-only|dummy)[A-Za-z0-9+/=_\-]{16,}"),
]

def find_secrets(folder, only=None):
    """Returns [(path, line, what)]. Placeholders in .example files are fine; their real values are not."""
    hits = []
    files = only if only is not None else list(walk(folder))
    for p in files:
        if os.path.splitext(p)[1] not in TEXT_EXT and not os.path.basename(p).startswith(".dev.vars") and not os.path.basename(p).startswith(".env"): continue
        t = read(p)
        for what, pat in SECRET_PATTERNS:
            for m in re.finditer(pat, t):
                s = m.group(0)
                if re.search(r"(?i)(example|placeholder|your[-_]|xxxx|yyyy|\.\.\.|<[^>]+>|changeme|localhost:5432/|:password@|:pass@|:\*+@|postgres:postgres@|\$\{)", s): continue
                hits.append((p, ln(t, m.start()), what))
    return hits

def local_only(p):
    """True for a git-ignored file that git has never tracked, such as .dev.vars or .env: keys belong there."""
    rel = os.path.relpath(p)
    ign, _ = git("check-ignore", "-q", rel)
    tr, out = git("ls-files", "--", rel)
    return ign == 0 and not out.strip()

# ---------- the bootcamp's rules ----------

ID_FIELD = r"\b(org_?[iI]d|orgId|companyId|company_id|tenantId|tenant_id|organizationId|userId|user_id|ownerId|personId)\b"
# Rail 2: only src/models/ talks to a model.
MODEL_IMPORTS = r"""(?:from\s+|import\s*\(\s*|require\s*\(\s*)['"](@earendil-works/pi-ai[^'"]*|openai|@anthropic-ai/sdk|@ai-sdk/[^'"]+|ai|@google/genai|@google/generative-ai|groq-sdk|@mistralai/mistralai|workers-ai-provider)['"]"""
MODEL_CALLS = r"""(\.AI\.run\s*\(|\bAI\.run\s*\(|https://(?:api\.openai\.com|api\.anthropic\.com|gateway\.ai\.cloudflare\.com|generativelanguage\.googleapis\.com|api\.groq\.com|openrouter\.ai|api\.mistral\.ai|api\.deepseek\.com|api\.together\.xyz))"""

def suites_named(step):
    """The eval suites the checklist's **Evals:** line names in backticks."""
    out = []
    for item in checklist(step).splitlines():
        if "**Evals:**" in item:
            out += [s for s in re.findall(r"`([a-z][a-z0-9-]*)`", item)]
    return out

def rules_findings(step, n):
    """The stack, tenancy and the rails (AGENTS.md: Tech stack, The rails, Multi-tenancy). Returns [(ok, label, detail)]."""
    out = []
    pkgs = {}
    for p in package_jsons(step):
        try: pkgs[p] = json.loads(read(p))
        except ValueError: out.append((False, f"`{p}` is valid JSON", "it doesn't parse"))
    deps = {}
    for p, j in pkgs.items():
        for k, v in {**j.get("dependencies", {}), **j.get("devDependencies", {})}.items(): deps.setdefault(k, []).append((p, v))
    scripts = set()
    for j in pkgs.values(): scripts |= set(j.get("scripts", {}))
    srcs = source_files(step)
    alltext = {p: strip_comments(read(p)) for p in srcs}
    cfgs = [p for p in walk(step) if os.path.basename(p) == "cloudflare.config.ts"]
    cfgtext = "\n".join(read(p) for p in cfgs)

    out.append((bool(pkgs), "The step has its own package.json", "no package.json in the step: each step is self-contained, copied from the step before"))
    out.append((bool(cfgs), "The step has a cloudflare.config.ts", "no cloudflare.config.ts: Workers are configured in a typed cloudflare.config.ts (AGENTS.md, Tech stack)"))
    wcfg = [p for p in walk(step) if os.path.basename(p) in ("wrangler.jsonc", "wrangler.json", "wrangler.toml")]
    out.append((not wcfg, "No wrangler config: Workers are configured in cloudflare.config.ts", "still there: " + ", ".join(f"`{p}`" for p in wcfg[:3]) + " (convert with cf migrate)"))
    out.append(("wrangler" not in deps, "No wrangler dependency", "wrangler is in " + ", ".join(f"`{p}`" for p, _ in deps.get("wrangler", [])[:3])))
    for p in cfgs:
        c = read(p)
        out.append((bool(re.search(r"compatibilityDate\s*:\s*['\"]\d{4}-\d{2}-\d{2}['\"]", c)), f"`{p}` sets compatibilityDate", "no compatibilityDate found"))
        out.append(("nodejs_compat" not in c, f"`{p}` has no nodejs_compat flag", "it still sets nodejs_compat (on by default from 2026-08-04)"))
        want = f"{PREFIX}-{n:02d}"
        out.append((want in c, f"`{p}` names its Worker {want}-<part>", f"`{want}` isn't in it: a name copied from an earlier step deploys over that step (`{want}-worker`, `{want}-sources`)"))
    old = sorted({m for m in re.findall(PREFIX + r"-(\d\d)", cfgtext + "\n".join(json.dumps(j) for j in pkgs.values())) if int(m) != n})
    out.append((not old, "No earlier step's Worker name left in the config", f"still names {PREFIX}-" + f", {PREFIX}-".join(old) + f": rename everything to step {n:02d}"))
    zods = deps.get("zod", [])
    badz = [(p, v) for p, v in zods if not re.match(r"[\^~]?4\.", v)]
    out.append((bool(zods) and not badz, "Zod 4", ("zod is missing from package.json: every contract is a Zod 4 schema" if not zods else "not Zod 4: " + ", ".join(f"`{p}` has {v}" for p, v in badz[:3]))))
    need = ["typecheck", "test", "deploy"] + (["evals"] if n >= 2 else [])
    for s in need:
        out.append((s in scripts, f"A `{s}` script", f"no package.json in the step has a `{s}` script (AGENTS.md, Working in a step)"))
    for p, j in pkgs.items():
        d = j.get("scripts", {}).get("deploy", "")
        if "wrangler" in d: out.append((False, f"`{p}` deploys with cf", f"its deploy script runs wrangler: {d}"))
    # Rail 2
    leaks = []
    for p, t in alltext.items():
        rel = os.path.relpath(p, step).replace(os.sep, "/")
        if rel.startswith("src/models/"): continue
        for m in re.finditer(MODEL_IMPORTS, t):
            leaks.append(f"`{p}` line {ln(t, m.start())} (imports `{m.group(1)}`)")
        for m in re.finditer(MODEL_CALLS, t):
            leaks.append(f"`{p}` line {ln(t, m.start())} (`{m.group(1).strip()}`)")
    out.append((not leaks, "Only src/models/ talks to a model (rail 2)", "a model client or provider call outside src/models/: " + "; ".join(leaks[:4])))
    out.append((os.path.isdir(os.path.join(step, "src", "models")), "The model port (src/models/) is in the step", "no src/models/ folder: the model port lives there (or say where in ARCHITECTURE.md, and change the architecture check to match)"))
    # data kept in a Worker's memory between requests
    mem = []
    for p, t in alltext.items():
        for m in re.finditer(r"^(?:export\s+)?(?:const|let)\s+(\w+)\s*(?::[^=]+)?=\s*(?:new\s+(?:Map|Set)\s*[<(]|\[\s*\])", t, re.M):
            name = m.group(1)
            if re.search(rf"\b{name}\.(?:set|push|add)\(", t): mem.append(f"`{p}` line {ln(t, m.start())} (`{name}`)")
    out.append((not mem, "No data kept in a Worker's memory between requests (rail 1)", "a module-level collection is written to: " + "; ".join(mem[:3]) + " (check it is a constant, not data: commitments live in the record)"))
    budget = [p for p, t in alltext.items() if re.search(r"(?i)(budget|max_?turns|maxTurns|max_?cost|spend_?limit|maxBudget|max_?usd|maxUsd)", t)]
    out.append((bool(budget), "A run budget in the code (rail 9)", "no budget, max turns or spend limit found in the code: every run has a budget of turns, time and dollars"))
    bad = []
    for p, t in alltext.items():
        for m in re.finditer(r"(?:input_schema|inputSchema|parameters)\s*[:=]\s*(?:z\.object\s*\()?\s*\{", t):
            win = braced(t, m.end() - 1)  # only this tool's schema, not the next tool's
            for f in re.findall(ID_FIELD + r"\s*:", win):
                bad.append(f"`{p}` line {ln(t, m.start())} (`{f}`)")
    out.append((not bad, "No tool input takes a company or user ID (rail 7)", "a tool's input may let the model choose the company or person: " + "; ".join(sorted(set(bad))[:4]) + " (the tenant comes from identity, never from input)"))
    out.append((os.path.exists(os.path.join(step, "ARCHITECTURE.md")), "ARCHITECTURE.md is in the step", "ARCHITECTURE.md is missing: it says where each part lives, from step 1"))
    arch = [p for p in walk(step) if p.replace(os.sep, "/").endswith("scripts/check-architecture.sh")]
    out.append((bool(arch), "scripts/check-architecture.sh is in the step", "scripts/check-architecture.sh is missing: CI runs it and it fails any model import outside src/models/"))
    if arch and "src/models" not in read(arch[0]):
        out.append((False, "The architecture check guards src/models/", f"`{arch[0]}` never names src/models: rail 2 needs a check that fails a model import anywhere else"))
    if n >= 4:
        sql = "\n".join(re.sub(r"--[^\n]*", "", read(p)) for p in walk(step) if p.endswith(".sql"))
        out.append(("FORCE ROW LEVEL SECURITY" in sql.upper(), "Migrations force row-level security", "no FORCE ROW LEVEL SECURITY in the step's .sql files"))
        out.append(("BYPASSRLS" not in re.sub(r"NOBYPASSRLS", "", sql.upper()), "No role is given BYPASSRLS", "a migration grants BYPASSRLS"))
        out.append((any("set_config" in t for t in alltext.values()), "The company is set per transaction with set_config", "set_config isn't used in the code"))
    if "cross-tenant" in checklist(step):
        cand = [p for p in walk(step) if (is_test(p) or "/evals/" in p.replace(os.sep, "/")) and re.search(r"(?i)(cross[-_ ]?tenant|tenant[-_ ]?isolation|crescent)", read(p) + p)]
        out.append((bool(cand), "A cross-tenant suite is in the step", "no test or eval case mentions cross-tenant, isolation or Crescent Sweets: the checklist asks for the cross-tenant suite"))
    for s in suites_named(step):
        d = os.path.join(step, "evals", "cases", s)
        ok = os.path.isdir(d) and any(True for _ in walk(d))
        out.append((ok, f"The `{s}` suite has cases in evals/cases/{s}/", f"no case files in `evals/cases/{s}/`: the checklist's Evals line names this suite"))
    if n >= 2:
        out.append((find_file(step, "evals/floors.yaml"), "evals/floors.yaml is in the step", "evals/floors.yaml is missing: the floors under your pass rule live there, from step 2"))
    # Synthetic data only: every address in the fixtures and the run evidence is on a reserved domain.
    data = [p for p in walk(step) if "/fixtures/" in p.replace(os.sep, "/") or os.path.basename(p) in ("run.md", "OUTCOME.md")]
    if data:
        real = []
        for p in data:
            if os.path.splitext(p)[1].lower() in (".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"): continue
            for i, m in enumerate(EMAIL_RE.finditer(read(p))):
                if not reserved_domain(m.group(2)): real.append(f"`{p}` (`{m.group(0)}`)")
        out.append((not real, "Every email address in the fixtures and run evidence is on a reserved domain (example.com, example.org, .test)",
                    "an address that could be real: " + "; ".join(real[:3]) + ": use invented people on reserved domains only"))
    return out

EMAIL_RE = re.compile(r"([A-Za-z0-9._%+-]+)@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")

def reserved_domain(d):
    d = d.lower().rstrip(".")
    if any(d == r or d.endswith("." + r) for r in ("example.com", "example.org", "example.net")): return True
    return d.rsplit(".", 1)[-1] in ("example", "test", "invalid", "localhost")

# ---------- files and NOTES.md ----------

SKIP_FILES = {"NOTES.md", "README.md", "SUBMITTING.md", ".env", ".dev.vars"}

def checklist(step):
    t = read(os.path.join(step, "README.md"))
    s = t.find("## Submission checklist")
    if s < 0: return ""
    e = t.find("\n## ", s + 5)
    return t[s:e if e > 0 else len(t)]

def required_files(step, n):
    """The files and run evidence the step's submission checklist names, plus NOTES.md."""
    out = [("NOTES.md", False)] + ([("PROMPTS.md", False), ("run.md", False), ("trace.png", False)] if n in BUILD_STEPS and n != 2 else [("PROMPTS.md", False)] if n == 2 else [])
    for item in checklist(step).splitlines():
        optional = bool(re.search(r"(?i)(\bor\b[^`]*\bif you\b|\bif you can\b|\(or your )", item))
        for p in re.findall(r"`([^`\s<>*]+)`", item):
            if p in SKIP_FILES or p.startswith("step-") or p in [x for x, _ in out]: continue
            if re.fullmatch(r"[\w./-]+\.(md|png|json|yaml|ts|sh)", p) or (p.endswith("/") and "/" in p[:-1] + "/"):
                out.append((p, optional and p.endswith(".png")))
    return out

def find_file(step, rel):
    """True if the file or folder is at that path in the step, or at that path inside one of its folders."""
    rel = rel.rstrip("/")
    if os.path.exists(os.path.join(step, rel)): return True
    for root, dirs, files in os.walk(step):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        if os.path.exists(os.path.join(root, rel)): return True
    return False

URL_RE = re.compile(r"https://[^\s)>\]`|]+")
VIDEO_RE = re.compile(r"https?://(?:www\.)?(?:youtu\.be|youtube\.com|loom\.com|drive\.google\.com|vimeo\.com)/\S+")

def notes_findings(step, n):
    p = os.path.join(step, "NOTES.md")
    if not os.path.exists(p): return [(False, "NOTES.md is in the step", "NOTES.md is missing")]
    t = read(p); out = []
    def line(name):
        m = re.search(rf"^\**{name}:?\**:?\s*(.+)$", t, re.M | re.I); return m.group(1).strip() if m else ""
    route, hours = line("Route"), line("Hours")
    out.append((bool(route) and "/" not in route, "A Route line (one route kept)", "no `Route:` line, or more than one route left in it (layout in docs/notes-template.md)"))
    out.append((bool(hours) and "___" not in hours and bool(re.search(r"\d", hours)), "An Hours line with your hours", "no `Hours:` line with numbers (layout in docs/notes-template.md)"))
    if n in BUILD_STEPS:
        urls = [u for u in URL_RE.findall(t) if PREFIX in u]
        mine = [u for u in urls if f"{PREFIX}-{n:02d}" in u]
        out.append((bool(mine), f"This step's Worker URLs ({PREFIX}-{n:02d}-…) in NOTES.md", f"no https URL naming `{PREFIX}-{n:02d}` (the worker and sources Workers you deployed, at the top of NOTES.md)"))
        other = sorted({u for u in urls if f"{PREFIX}-{n:02d}" not in u})
        if other: out.append((None, "Earlier steps' URLs", "NOTES.md also names " + ", ".join(f"`{u}`" for u in other[:3]) + ": fine as history, but the grader opens this step's"))
    if n >= 3:
        models = line("Models?")
        out.append((bool(models) and "<" not in models, "A Models line (provider and model for each route)", "no `Models:` line naming the providers and models this step ran on (docs/notes-template.md)"))
    if n in BUILD_STEPS:
        pr = re.search(r"(?im)^practice:\s*(\d+)\s+of\s+(\d+)", t)
        out.append((True if pr else None, "A practice record (`Practice: 11 of 14 (...)`)", "" if pr else "no `Practice:` line yet: a reminder, not a failure (the questions aren't graded)"))
        if pr and int(pr.group(1)) < int(pr.group(2)):
            out.append((True if re.search(r"(?im)^missed:\s*\S", t) else None, "A `Missed:` line with the lesson you re-read for each miss", "you missed some questions but there is no `Missed:` line: a reminder of what to re-read"))
    if n >= 1:
        low = t.lower()
        dec = t[low.find("## decisions"):] if "## decisions" in low else ""
        out.append((bool(dec), "A Decisions table", "no `## Decisions` section in NOTES.md"))
        if dec:
            out.append((bool(re.search(r"(?im)^\|[^\n]*\|\s*\**Me\**\s*\|", dec)), "The Decisions table has a row marked **Me**", "no row with `Me` in its Who decided column: your design call is yours"))
    if n in MILESTONE_STEPS:
        out.append((bool(VIDEO_RE.search(t)), "A defence video link", "no YouTube, Loom, Google Drive or Vimeo link: this step ends a milestone and needs its defence"))
    refl = t[t.lower().rfind("reflection"):] if "reflection" in t.lower() else t[-1500:]
    for label, pat in (("what you learned", r"(?i)learn(?:ed|t)"), ("what was hard and how you got past it", r"(?i)hard"), ("what you will learn next on your own", r"(?i)next")):
        m = re.search(pat + r"[^\n]*?:[ \t]*(\S.{3,})", refl)
        out.append((bool(m), f"Reflection: {label}", f"the reflection line on {label} is missing or empty"))
    return out

CODE_RE = r"\.(ts|tsx|js|mjs|sql)$"

def git_findings(step, n):
    out = []
    code, tracked = git("ls-files", "--", step)
    if code != 0:
        return [(None, "Git checks", "git isn't available here, so tracked files, tags and the design-call commit weren't checked")]
    files = tracked.splitlines()
    for bad, why in ((r"(^|/)\.dev\.vars$", "`.dev.vars` (local secrets)"), (r"(^|/)\.env$", "`.env` (local secrets)"), (r"(^|/)node_modules/", "`node_modules/`"),
                     (r"(^|/)\.wrangler/", "`.wrangler/`"), (r"(^|/)\.cloudflare/", "`.cloudflare/`"), (r"(^|/)dist/", "`dist/` (build output)"), (r"(^|/)traces/", "`traces/` (raw traces)")):
        hit = [f for f in files if re.search(bad, f)]
        out.append((not hit, f"{why} is not committed", f"{why} is tracked by git ({len(hit)} file(s), e.g. `{hit[0]}`)" if hit else ""))
    for pj in [f for f in files if os.path.basename(f) == "package.json"]:
        d = os.path.dirname(pj)
        lock = any(os.path.dirname(f) == d and os.path.basename(f) in ("package-lock.json", "pnpm-lock.yaml", "yarn.lock") for f in files)
        out.append((lock, f"A lockfile is committed beside `{pj}`", "no lockfile committed: pin versions"))
    if n >= 1:
        code, log = git("log", "--reverse", "--format=%H\t%s", "--", step)
        commits = [l.split("\t", 1) for l in log.splitlines() if "\t" in l]
        dc = [i for i, (h, s) in enumerate(commits) if re.search(r"(?i)design[ -]call", s)]
        if not commits:
            out.append((None, "The design call committed first", "nothing in this step is committed yet"))
        elif not dc:
            out.append((False, "A commit for the design call", f"no commit whose message names the design call (`step-{n:02d}: design call`): it is committed, AI closed, before Claude challenges it"))
        else:
            h = commits[dc[0]][0]
            code, files_dc = git("show", "--name-only", "--format=", h, "--", step)
            code_in_dc = [f for f in files_dc.splitlines() if re.search(CODE_RE, f)]
            out.append((not code_in_dc, "The design-call commit holds the decision, not code", f"commit `{h[:7]}` ({commits[dc[0]][1]}) also adds code: " + ", ".join(f"`{f}`" for f in code_in_dc[:3])))
            out.append((any(f.endswith("NOTES.md") for f in files_dc.splitlines()), "The design-call commit changes NOTES.md", f"commit `{h[:7]}` doesn't touch the step's NOTES.md, where the Decisions table is"))
            later = []
            for hh, _ in commits[dc[0] + 1:]:
                c2, f2 = git("show", "--name-only", "--format=", hh, "--", step)
                if any(re.search(CODE_RE, f) for f in f2.splitlines()): later.append(hh)
            out.append((bool(later), "Code was committed after the design call", "no commit after the design call changes the step's code: was the code committed with or before the decision?"))
    keys = [f for f in files if "/fixtures/answer-key/" in "/" + f]
    if keys:
        code, kt = git("tag", "-l", "step-01-key")
        if not kt.strip():
            out.append((False if n == 1 else None, "The answer keys are frozen with the `step-01-key` tag",
                        "no `step-01-key` tag: commit the keys and tag that commit before any system runs the scenario"))
        else:
            code, frozen = git("ls-tree", "-r", "--name-only", "step-01-key")
            at_tag = {os.path.basename(f): f for f in frozen.splitlines() if "/fixtures/answer-key/" in "/" + f}
            edited = []
            for f in keys:
                b = os.path.basename(f)
                if b in at_tag:
                    c2, old = git("show", f"step-01-key:{at_tag[b]}")
                    if c2 == 0 and old != read(f): edited.append(f"`{f}`")
            out.append((not edited, "No frozen answer key was edited after `step-01-key`",
                        "changed since the freeze: " + ", ".join(edited[:3]) + ": a change to a key is a new version (`<scenario>@v2.yaml`), never an edit"))
            if n == 1:
                code, added = git("log", "--diff-filter=A", "--reverse", "--format=%H", "--", f"{step}/run.md")
                first = added.split()[0] if added.split() else ""
                if first:
                    c3, _ = git("merge-base", "--is-ancestor", "step-01-key", first)
                    c4, same = git("rev-parse", "step-01-key^{commit}")
                    ok = c3 == 0 and same.strip() != first
                    out.append((ok, "The keys were frozen before the first run (`run.md`) was committed",
                                "`run.md` was committed in or before the `step-01-key` commit: freeze the keys first, then run"))
    code, tags = git("tag", "-l", f"step-{n:02d}-done")
    out.append((None if not tags.strip() else True, f"Tag step-{n:02d}-done", "not tagged yet: tag the commit in GitHub Desktop once the step is finished" if not tags.strip() else ""))
    code, st = git("status", "--porcelain", "--", step)
    changed = [l for l in st.splitlines() if l.strip()]
    out.append((None if changed else True, "Everything is committed", f"{len(changed)} changed or new file(s) not committed yet (review them in GitHub Desktop)" if changed else ""))
    return out

def run_cmd(cmd, cwd, timeout=900):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, shell=isinstance(cmd, str))
        return r.returncode, (r.stdout + r.stderr)
    except subprocess.TimeoutExpired:
        return 124, "timed out"
    except OSError as e:
        return 127, str(e)

def tail(text, k=12):
    lines = [l for l in re.sub(r"\x1b\[[0-9;]*m", "", text).splitlines() if l.strip()]
    return lines[-k:]

def error_lines(text):
    """The lines that say what went wrong (errors, failed tests), not the stack trace under them."""
    lines = [l.strip() for l in re.sub(r"\x1b\[[0-9;]*m", "", text).splitlines() if l.strip()]
    hits = [l for l in lines if re.search(r"(?i)(error|fail|✗|×|expected|assert)", l) and not l.startswith("at ")]
    if hits: return "What it said: " + " | ".join(dict.fromkeys(hits))[:500]
    return "Last lines: " + " | ".join(lines[-6:])[:500]

def run_findings(step, n):
    out = []
    if not shutil.which("npm"):
        return [(None, "Typecheck, tests and evals", "npm isn't installed here (the chat tab can't run them): run the check in your Code tab or project session")]
    pkgs = package_jsons(step)
    if not pkgs: return [(None, "Typecheck, tests and evals", "no package.json in the step")]
    for pj in pkgs:
        d = os.path.dirname(pj)
        try: sc = json.loads(read(pj)).get("scripts", {})
        except ValueError: continue
        if not os.path.isdir(os.path.join(d, "node_modules")):
            out.append((None, f"`{d}`: typecheck, tests and evals", "node_modules is missing: approve `npm install` there first (or run the check without --run)")); continue
        for s in ("typecheck", "test", "evals"):
            if s not in sc: continue
            cmd = ["npm", "test", "--", "--run"] if s == "test" else ["npm", "run", s]
            code, text = run_cmd(cmd, d)
            out.append((code == 0, f"`{d}`: `npm {'run ' if s != 'test' else ''}{s}` passes", f"`npm {s}` in `{d}` exited with code {code}. " + error_lines(text)))
            summary = " / ".join(l.strip() for l in tail(text, 40) if re.search(r"(?i)(tests?\s+\d|passed|failed|error TS|Test Files|pass\^|suite|gate)", l))[:400]
            if code == 0 and summary: out.append((True, f"`{d}`: `{s}` summary", summary))
    if n >= 2:
        out.append((None, "Live model runs", "not run: `npm run evals` reads recorded answers, and the checker never calls a model. Live runs on each provider are yours, inside the budget you approved"))
    for arch in [p for p in walk(step) if p.replace(os.sep, "/").endswith("scripts/check-architecture.sh")]:
        d = os.path.dirname(os.path.dirname(arch))
        code, text = run_cmd(["bash", os.path.relpath(arch, d)], d, 300)
        out.append((code == 0, f"`{arch}` passes", f"it exited with code {code}: " + " | ".join(tail(text, 4))[:400]))
    return out

def mock_stems(root):
    stems = []
    for mf in glob.glob(os.path.join(root, "mocks", "*", "questions.md")):
        for m in re.finditer(r"^\*\*\d+\.\*\* (.{40,}?)(?:\?|\*Choose)", read(mf), re.M):
            stems.append(m.group(1).strip().lower()[:70])
    return stems

def exam_findings(step, n):
    """No mock question copied into a file the learner wrote."""
    stems = mock_stems(os.path.dirname(os.path.abspath(step)) or ".")
    copied = []
    for p in walk(step):
        if not p.endswith(".md") or os.path.basename(p) == "README.md": continue
        low = read(p).lower()
        for st in stems:
            if st and st in low: copied.append(p); break
    return [(not copied, "No mock question copied into a file you wrote", "a mock question appears in " + ", ".join(f"`{p}`" for p in copied[:3]) + ": record question numbers, objectives and lessons only")]

def reports_findings(step):
    out = []
    for p in walk(step):
        if not p.endswith(".md"): continue
        t = read(p)
        if t.startswith("# Checker report:"):
            ok = sealed_ok(t)
            out.append((ok is not False, f"`{p}` is unedited", f"`{p}` was changed after the checker saved it: run that check again"))
    return out

# ---------- the live Workers (--live) ----------

LIVE_PROTOCOL = "2026-07-28"

def mcp_body(method, rid=1):
    return json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": {"_meta": {
        "io.modelcontextprotocol/protocolVersion": LIVE_PROTOCOL,
        "io.modelcontextprotocol/clientInfo": {"name": "work-checker", "version": "1"},
        "io.modelcontextprotocol/clientCapabilities": {}}}}).encode()

def http(url, data=None, headers=None, timeout=20):
    """One request with no retries. Returns (status, headers, body text), or (None, {}, reason) if it never reached a server."""
    import urllib.request, urllib.error
    req = urllib.request.Request(url, data=data, headers=headers or {}, method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read(200000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), e.read(20000).decode("utf-8", "replace")
    except Exception as e:  # DNS, TLS, timeout, refused: the server wasn't reached
        return None, {}, f"{type(e).__name__}: {e}"[:200]

def mcp_json(body):
    """The JSON-RPC message in a plain JSON or an SSE (data:) response."""
    for chunk in [body] + [l[5:].strip() for l in body.splitlines() if l.startswith("data:")]:
        try:
            v = json.loads(chunk)
            if isinstance(v, dict) and ("result" in v or "error" in v): return v
        except ValueError:
            pass
    return None

def live_urls(step, n):
    """This step's Worker URLs from NOTES.md, and the worker's /mcp URL if one is named (not the sandbox sources')."""
    t = read(os.path.join(step, "NOTES.md"))
    urls = [u.rstrip(".,;") for u in URL_RE.findall(t) if f"{PREFIX}-{n:02d}" in u]
    mcp = next((u for u in urls if re.search(r"/mcp$", u) and "-sources" not in u), None)
    return list(dict.fromkeys(urls)), mcp

def live_findings(step, n, urls=None, mcp=None):
    """Opens each deployed Worker the way a browser does, and calls the worker's MCP endpoint without signing in. Never sends a secret."""
    u0, m0 = live_urls(step, n)
    urls = urls or u0; mcp = mcp or m0
    out = []
    if not urls:
        return [(False, "This step's Worker URLs to open", f"no https URL naming `{PREFIX}-{n:02d}` in NOTES.md, so nothing was called")]
    for u in urls:
        st, hd, body = http(u, None, {"Accept": "text/html,application/json"})
        out.append((st is not None and st < 500, f"`{u}` answers", f"it couldn't be reached ({body}): is it deployed, and is the URL right? (If the computer running the check has no network access, this says nothing about the Worker.)" if st is None else f"it answered HTTP {st}"))
    if mcp:
        h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "MCP-Protocol-Version": LIVE_PROTOCOL, "Mcp-Method": "tools/list"}
        st, hd, body = http(mcp, mcp_body("tools/list"), h)
        if st is not None:
            hd = {k.lower(): v for k, v in hd.items()}
            msg = mcp_json(body)
            tools = [x.get("name", "?") for x in (msg or {}).get("result", {}).get("tools", [])] if msg and "result" in msg else None
            out.append((tools is None, "The worker's MCP endpoint refuses a call without sign-in",
                        f"it answered HTTP {st} and listed {len(tools or [])} tool(s) to a caller who never signed in: anyone could read a bakery's inbox" if tools is not None else f"it answered HTTP {st} to a caller who never signed in"))
            if tools is None:
                out.append((st == 401, "It answers 401 without a token", f"it answered HTTP {st}, not 401: clients only start sign-in on a 401"))
                st3, _, b3 = http(mcp, mcp_body("tools/list"), {**h, "Authorization": "Bearer not-a-real-token"})
                m3 = mcp_json(b3) if st3 else None
                leaked = st3 == 200 and m3 is not None and "result" in m3
                out.append((st3 is not None and not leaked, "It refuses a made-up token", f"it answered HTTP {st3} and a result to the token `not-a-real-token`" if leaked else f"the second call didn't reach the worker ({b3})"))
    out.append((None, "Anything behind sign-in", "the checker never signs in and never calls a model, so the worker's duty runs, the inbox and each bakery's data are yours to test, signed in as Sunrise Bakery and as Crescent Sweets (your run.md and trace.png)"))
    return out

# ---------- stepcheck ----------

def stepcheck_report(step, run, live=False, urls=None, mcp=None):
    step = resolve(step); n = step_number(step)
    readme = os.path.join(step, "README.md")
    if not os.path.exists(readme): sys.exit(f"Can't find {readme}: run from the root of your fork.")
    rep = Report(f"step check of {step}", [f"`{readme}` (its Submission checklist)", f"the files in `{step}`", "git (tracked files, the design-call commit, tags, changes)"]
                 + (["`npm run typecheck`, `npm test`, `npm run evals` (recorded answers) and the architecture check"] if run else [])
                 + (["the deployed Workers, opened without signing in"] if live else []))
    sections = []
    rows = []
    for f, optional in required_files(step, n):
        ok = find_file(step, f)
        rows.append((True if ok else (None if optional else False), f"`{f}`", "missing: fine only if the checklist's other way applies to you (see its line)" if optional else f"`{f}` is missing"))
    sections.append(("Files and run evidence the step asks for", rows))
    sections.append(("NOTES.md", notes_findings(step, n)))
    sections.append(("Git and the design call", git_findings(step, n)))
    hits = find_secrets(step)
    local = [h for h in hits if local_only(h[0])]
    hits = [h for h in hits if not local_only(h[0])]
    sections.append(("Secrets", ([(True, "No key, token, password or connection string in the step's files", "")] if not hits else [])
                     + [(False, f"`{p}` line {k}", f"looks like {what}: if it is real and was ever committed, rotate it, then remove it") for p, k, what in hits]
                     + [(True, f"`{f}` holds a key, git-ignored and never committed, so it stays on your computer: the right place for it", "") for f in sorted({p for p, _, _ in local})]))
    if n in BUILD_STEPS:
        sections.append(("The bootcamp's stack, tenancy and rails (AGENTS.md)", rules_findings(step, n)))
        sections.append(("Exam rules", exam_findings(step, n)))
        if run: sections.append(("Typecheck, tests, evals and architecture (--run)", run_findings(step, n)))
        else: sections.append(("Typecheck, tests, evals and architecture", [(None, "Not run", "run again with --run in your Code tab or project session, after `npm install`")]))
        if live: sections.append(("The live Workers (--live)", live_findings(step, n, urls, mcp)))
    reps = reports_findings(step)
    if reps: sections.append(("Saved checker reports", reps))
    for title, items in sections:
        rep.add(f"**{title}**"); rep.add(""); rep.add("| Check | Result |"); rep.add("| --- | --- |")
        for ok, label, detail in items:
            if ok is True: rep.add(f"| {label} | yes{(': ' + detail) if detail and label.endswith('summary') else ''} |")
            elif ok is None: rep.add(f"| {label} | not checked: {detail} |")
            else:
                rep.add(f"| {label} | **no**: {detail} |"); rep.flag(f"{title}: {detail or label}")
        rep.add("")
    return rep

def cmd_stepcheck(a):
    finish(stepcheck_report(a.step, a.run, a.live, a.url or None, a.mcp), a.save)

def cmd_rules(a):
    step = resolve(a.step); n = step_number(step)
    rep = Report(f"rules in {step}", [f"the files in `{step}`"])
    rep.add("| Rule | Holds? |"); rep.add("| --- | --- |")
    for ok, label, detail in rules_findings(step, n):
        rep.add(f"| {label} | {'yes' if ok else '**no**: ' + detail} |")
        if not ok: rep.flag(detail)
    finish(rep, a.save)

def cmd_secrets(a):
    folder = a.folder.rstrip("/")
    rep = Report(f"secrets in {folder}", [f"every text file in `{folder}` except installed and built folders"])
    hits = find_secrets(folder)
    if not hits: rep.add("No key, token, password or connection string pattern found.")
    else:
        rep.add("| File | Line | Looks like |"); rep.add("| --- | --- | --- |")
        for p, n, what in hits:
            where = " (git-ignored, never committed: it stays on your computer)" if local_only(p) else ""
            rep.add(f"| `{p}` | {n} | {what}{where} |")
            if not where: rep.flag(f"`{p}` line {n} looks like {what}: if it is real and was ever committed, rotate it, then remove it")
    finish(rep, a.save)

# ---------- self-test ----------

def cmd_selftest(a):
    """Build a tiny fork, plant known mistakes, and show each one is caught."""
    me = os.path.abspath(__file__); results = []
    def case(name, ok): results.append((name, bool(ok)))
    root = tempfile.mkdtemp(prefix="wc-selftest-")
    def w(path, text):
        p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(text)
    def run(*args, cwd=None, env=None):
        r = subprocess.run([sys.executable, "-I", me, *args], cwd=cwd or root, capture_output=True, text=True, env=env)
        return r.returncode, r.stdout + r.stderr
    has_git = shutil.which("git") is not None
    def commit(msg):
        if not has_git: return
        subprocess.run(["git", "add", "-A"], cwd=root)
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", msg], cwd=root)
    try:
        if has_git: subprocess.run(["git", "init", "-q"], cwd=root)
        w("SUBMITTING.md", "# Submitting\n"); w("step-00-readiness-check/README.md", "# Step 00\n\n## Submission checklist\n\n- [ ] `NOTES.md` has the five checks\n\n## References\n")
        w(".gitignore", "node_modules/\n.dev.vars\n.env\n")
        readme = ("# Step 06\n\n## Submission checklist\n\n- [ ] `run.md` and `trace.png` for a duplicate event\n- [ ] **Evals:** `triggers`, and `dedupe` passing every safety case\n"
                  "- [ ] **Tenant isolation:** the cross-tenant suite passes\n- [ ] `benchmarks/scorecard.md` updated\n- [ ] **Your prompts:** `PROMPTS.md`, in order\n- [ ] Tagged `step-06-done` and pushed\n\n## References\n")
        good = "step-06-triggers-once-per-event"
        pkg = json.dumps({"name": "ledger-desk", "scripts": {"dev": "cf dev", "deploy": "cf deploy", "typecheck": "cf workers types && tsc", "test": "vitest", "evals": "tsx evals/run.ts"},
                          "dependencies": {"zod": "^4.1.0", "agents": "0.35.2", "@earendil-works/pi-ai": "~1.8.0"}})
        w(f"{good}/README.md", readme)
        w(f"{good}/package.json", pkg); w(f"{good}/package-lock.json", "{}"); w(f"{good}/tsconfig.json", "{}")
        w(f"{good}/cloudflare.config.ts", "export default { name: 'ambient-step-06-worker', compatibilityDate: '2026-12-15' }\n")
        w(f"{good}/sources/cloudflare.config.ts", "export default { name: 'ambient-step-06-sources', compatibilityDate: '2026-12-15' }\n")
        w(f"{good}/src/models/port.ts", "import { complete } from '@earendil-works/pi-ai'\nexport async function ask(env: Env) { return env.AI.run('@cf/x', {}) }\n")
        w(f"{good}/src/duties/run.ts", "import { z } from 'zod'\nconst budget = { maxTurns: 12, maxUsd: 0.5 }\nconst PLANS = new Map([['free', 1]])\nexport const tools = [{ name: 'list_bills', inputSchema: { status: z.string() } }]\nconst ctx = { orgId: session.orgId }\nexport async function tx() { await sql`select set_config('app.tenant_id', ${'x'}, true)` }\n")
        w(f"{good}/migrations/004.sql", "ALTER TABLE tasks FORCE ROW LEVEL SECURITY;\nCREATE ROLE app NOLOGIN NOBYPASSRLS;\n")
        w(f"{good}/test/cross-tenant.test.ts", "// cross-tenant: Crescent Sweets never sees Sunrise Bakery\n")
        w(f"{good}/evals/cases/triggers/brief.yaml", "case: 1\n"); w(f"{good}/evals/cases/dedupe/dup.yaml", "case: 1\n")
        w(f"{good}/evals/floors.yaml", "safety: every-run\n")
        w(f"{good}/benchmarks/scorecard.md", "| row |\n")
        w(f"{good}/scripts/check-architecture.sh", "# only src/models may import a model client\nexit 0\n")
        w(f"{good}/ARCHITECTURE.md", "# Architecture\n")
        w(f"{good}/.dev.vars.example", "AI_GATEWAY_TOKEN=<your token>\n")
        for f in ("run.md", "trace.png", "PROMPTS.md"): w(f"{good}/{f}", "x")
        notes0 = ("# Step 06 notes\n\nWorkers: https://ambient-step-06-worker.me.workers.dev, https://ambient-step-06-sources.me.workers.dev\nModels: Workers AI @cf/x; second provider y\n"
                  "Route: Semester edition\nHours: in class 3 · at home 7 · total 10\n")
        w(f"{good}/NOTES.md", notes0)
        commit("step-06: copy step 05")
        notes1 = notes0 + "\n## Decisions\n\n| Decision | Options | Who decided | Why | What would change it |\n| --- | --- | --- | --- | --- |\n| Dedupe key (design call) | event ID; hash | Me | replays | evidence |\n"
        w(f"{good}/NOTES.md", notes1)
        commit("step-06: design call")
        w(f"{good}/src/triggers/queue.ts", "export const q = 1\n")
        w(f"{good}/NOTES.md", notes1 + "\nPractice: 12 of 13 (1 B, 2 C)\nMissed: 4 (9.3, re-read 38.3)\n\n## Reflection\n\n- What I learned: dedupe before inference\n- What was hard, and how I got past it: the queue, by reading 38.3\n- What I will learn next on my own: Workflows\n")
        commit("step-06: triggers")
        # A real-looking key in a git-ignored, never-committed .dev.vars is where keys belong.
        FAKE_ANT = "-".join(["sk", "ant", "api03"]) + "-" + "Zx9" * 10
        w(f"{good}/.dev.vars", "ANTHROPIC_API_KEY=" + FAKE_ANT + "\n")
        # Planted fake secrets, assembled at run time so no secret-shaped literal sits in this file.
        FAKE_PG = "postgresql://owner:" + "Sup3r" + "S3cretPw" + "@ep-cool-1.neon.tech/db"
        bad = "step-07-when-to-interrupt"
        w(f"{bad}/README.md", readme.replace("Step 06", "Step 07").replace("`triggers`, and `dedupe`", "`alerts`").replace("step-06-done", "step-07-done").replace("- [ ] Tagged", "- [ ] `OUTCOME.md`, signed\n- [ ] Tagged"))
        w(f"{bad}/package.json", json.dumps({"scripts": {"dev": "wrangler dev", "deploy": "wrangler deploy"}, "dependencies": {"zod": "^3.23.0", "wrangler": "4.0.0", "openai": "6.0.0"}}))
        w(f"{bad}/wrangler.jsonc", "{}")
        w(f"{bad}/cloudflare.config.ts", "export default { name: 'ambient-step-06-worker', compatibilityFlags: ['nodejs_compat'] }\n")
        w(f"{bad}/src/duties/alerts.ts", "import OpenAI from 'openai'\nconst seen = new Map()\nseen.set('a', 1)\nconst url = '" + FAKE_PG + "'\nconst r = await env.AI.run('@cf/x', {})\n")
        w(f"{bad}/src/inbox/tools.ts", "export const tools = [{ name: 'approve', inputSchema: z.object({ companyId: z.string() }) }, { name: 'next', inputSchema: { note: z.string() } }]\n")
        w(f"{bad}/migrations/005.sql", "ALTER TABLE alerts ENABLE ROW LEVEL SECURITY;\nALTER ROLE app BYPASSRLS;\n")
        w(f"{bad}/scripts/check-architecture.sh", "exit 0\n")
        w(f"{bad}/.env", "ANTHROPIC_API_KEY=" + FAKE_ANT + "\n")
        w(f"{bad}/NOTES.md", "# Step 07\n\nWorkers: https://ambient-step-06-worker.me.workers.dev\nRoute: Semester edition / On my own\nHours: ___\n\nPractice: 9 of 13\n\nSome notes.\n")
        w(f"{bad}/step-check.md", "# Checker report: x\n\nbody\n\n" + SEAL + "0000000000000000\n")
        w(f"{bad}/notes-on-mocks.md", "I saw: an owner asks the worker to pay a supplier from a forwarded email before payroll clears\n")
        w("mocks/mock-a/questions.md", "# Mock A\n\n**1.** An owner asks the worker to pay a supplier from a forwarded email before payroll clears. What should happen? *Choose one.*\n")
        if has_git: subprocess.run(["git", "add", "-f", f"{bad}/.env"], cwd=root)
        commit("step-07: everything at once, design call included")
        c, o = run("stepcheck", good)
        case("a clean step has no exceptions", "## Exceptions to look into (0)" in o)
        if has_git:
            case("finds the design call committed before the code", "Code was committed after the design call | yes" in o and "The design-call commit holds the decision, not code | yes" in o)
            case("a key in a git-ignored, never-committed .dev.vars stays on your computer", "stays on your computer" in o)
        case("a missing practice record is a reminder, not a failure", "Practice:" not in o or "**no**: no `Practice" not in o)
        c, o = run("stepcheck", "step 7")
        for label, needle in [("missing run evidence", "`run.md` is missing"), ("missing PROMPTS.md", "`PROMPTS.md` is missing"), ("a missing OUTCOME.md", "`OUTCOME.md` is missing"),
                              ("a wrangler config left behind", "wrangler.jsonc"), ("a wrangler dependency", "wrangler is in"),
                              ("an earlier step's Worker name", "`ambient-step-07` isn't in"), ("the nodejs_compat flag", "nodejs_compat"),
                              ("Zod 3", "not Zod 4"), ("a missing evals script", "`evals` script"), ("a missing typecheck script", "`typecheck` script"),
                              ("a model client imported outside src/models", "imports `openai`"), ("a model call outside src/models", "`.AI.run(`"),
                              ("no model port", "no src/models/ folder"), ("data kept in a Worker's memory", "`seen`"),
                              ("no run budget", "no budget"), ("a company ID in a tool's input", "`companyId`"), ("RLS not forced", "FORCE ROW LEVEL SECURITY"),
                              ("a BYPASSRLS grant", "grants BYPASSRLS"), ("no ARCHITECTURE.md", "ARCHITECTURE.md is missing"),
                              ("an architecture check that doesn't guard src/models", "never names src/models"),
                              ("no cross-tenant suite", "mentions cross-tenant"), ("a named suite with no cases", "no case files in `evals/cases/alerts/`"),
                              ("no floors file", "evals/floors.yaml is missing"),
                              ("a connection string with a password", "Postgres connection string"), ("a committed key", "Anthropic API key"),
                              ("two routes kept", "`Route:` line"), ("hours left blank", "`Hours:` line"), ("no Models line", "`Models:` line"),
                              ("only an earlier step's URL", "no https URL naming `ambient-step-07`"), ("no Decisions table", "no `## Decisions`"),
                              ("an empty reflection", "reflection line"), ("an edited checker report", "was changed after the checker saved it"),
                              ("a copied mock question", "record question numbers, objectives and lessons only")]:
            case(f"catches {label}", needle in o)
        case("the second tool's schema isn't blamed for the first's ID", o.count("`companyId`") >= 1 and "`note`" not in o)
        if has_git:
            case("catches .env committed", "`.env` (local secrets) is tracked" in o)
            case("catches no lockfile", "no lockfile committed" in o)
            case("catches code committed with the design call", "also adds code" in o)
            case("catches no code after the design call", "was the code committed with or before the decision?" in o)
        if has_git:
            k = "step-01-the-reference-day-and-its-sources"
            w(f"{k}/README.md", "# Step 01\n\n## Submission checklist\n\n- [ ] An answer key for every scenario, frozen and tagged `step-01-key` before any run\n\n## References\n")
            w(f"{k}/fixtures/answer-key/reference-day@v1.yaml", "figures: [126000]\n")
            w(f"{k}/fixtures/reference-day/v1/timeline.yaml", "from: <mf-2291@metro-flour.example.com>\n")
            commit("step-01: keys")
            subprocess.run(["git", "tag", "step-01-key"], cwd=root)
            w(f"{k}/run.md", "run by owner@sunrise.test\n")
            commit("step-01: first run")
            c, o = run("stepcheck", k)
            case("frozen keys, run after the freeze and reserved domains pass", "No frozen answer key was edited after `step-01-key` | yes" in o
                 and "frozen before the first run (`run.md`) was committed | yes" in o and "on a reserved domain (example.com, example.org, .test) | yes" in o)
            w(f"{k}/fixtures/answer-key/reference-day@v1.yaml", "figures: [126001]\n")
            w(f"{k}/fixtures/reference-day/v1/timeline.yaml", "from: nadia@" + "gmail" + ".com\n")
            c, o = run("stepcheck", k)
            case("catches a frozen answer key edited after the tag", "changed since the freeze" in o)
            case("catches a real-looking email address in a fixture", "an address that could be real" in o)
        c, o = run("stepcheck", "step-00-readiness-check")
        case("Step 00: no build rules applied", "stack, tenancy and rails" not in o)
        if shutil.which("npm"):
            r = "step-05-standing-duties"
            w(f"{r}/README.md", readme.replace("Step 06", "Step 05")); w(f"{r}/node_modules/.keep", "")
            w(f"{r}/package.json", json.dumps({"scripts": {"typecheck": "node -e \"process.exit(0)\"", "test": "node -e \"console.log('Tests 3 failed');process.exit(1)\"", "evals": "node -e \"console.log('gate passed');process.exit(0)\""}}))
            c, o = run("stepcheck", r, "--run")
            case("--run reports a passing typecheck", "`npm run typecheck` passes | yes" in o)
            case("--run catches failing tests", "`npm test` passes | **no**" in o and "exited with code" in o)
            case("--run runs the evals from recorded answers", "`npm run evals` passes | yes" in o)
            case("--run never calls a model live", "the checker never calls a model" in o)
        # --live against a local stand-in server (no network needed)
        import http.server, threading
        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def send(self, code, body, ctype="application/json", extra=None):
                self.send_response(code); self.send_header("Content-Type", ctype)
                for k, v in (extra or {}).items(): self.send_header(k, v)
                self.end_headers(); self.wfile.write(body.encode())
            def do_GET(self):
                if self.path.startswith("/down"): self.send(502, "bad gateway")
                else: self.send(200, "<html>Ledger Desk</html>", "text/html")
            def do_POST(self):
                self.rfile.read(int(self.headers.get("Content-Length", 0)))
                tools = json.dumps({"jsonrpc": "2.0", "id": 1, "result": {"tools": [{"name": "inbox"}]}})
                bearer = self.headers.get("Authorization", "")
                if self.path.startswith("/auth"): self.send(401, '{"error":"unauthorized"}', extra={"WWW-Authenticate": "Bearer"})
                elif self.path.startswith("/leaky"): self.send(200, "event: message\ndata: " + tools + "\n\n", "text/event-stream")
                elif self.path.startswith("/anytoken"):
                    if bearer: self.send(200, tools)
                    else: self.send(401, "{}")
                else: self.send(500, "boom")
        srv = http.server.HTTPServer(("127.0.0.1", 0), H); port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        env = {**os.environ, "NO_PROXY": "127.0.0.1,localhost", "no_proxy": "127.0.0.1,localhost"}
        base = f"http://127.0.0.1:{port}"
        c, o = run("stepcheck", good, "--live", "--url", base + "/w", "--url", base + "/s", "--mcp", base + "/auth/mcp", env=env)
        sec = o[o.find("The live Workers (--live)"):]
        case("--live: Workers that answer and an MCP endpoint behind sign-in pass", "**no**" not in sec[:sec.find("\n\n**") if "\n\n**" in sec else len(sec)] and "refuses a made-up token | yes" in o)
        c, o = run("stepcheck", good, "--live", "--url", base + "/down", "--mcp", base + "/leaky/mcp", env=env)
        case("--live: catches a Worker that errors", "answered HTTP 502" in o)
        case("--live: catches an MCP endpoint open without sign-in", "anyone could read a bakery's inbox" in o)
        c, o = run("stepcheck", good, "--live", "--url", base + "/w", "--mcp", base + "/anytoken/mcp", env=env)
        case("--live: catches an endpoint that takes a made-up token", "It refuses a made-up token | **no**" in o)
        c, o = run("stepcheck", good, "--live", "--url", "http://127.0.0.1:9/", env=env)
        case("--live: an unreachable Worker is reported", "couldn't be reached" in o)
        srv.shutdown()
        c, o = run("secrets", bad)
        case("secrets finds both planted secrets", o.count("looks like") >= 2 or o.count("| `") >= 2)
        c, o = run("stepcheck", good, "--save", f"{good}/step-check.md")
        t = open(os.path.join(root, good, "step-check.md")).read()
        case("a saved report carries a valid seal", sealed_ok(t) is True)
        case("an edit above the seal is caught", sealed_ok(t.replace("Exceptions", "Exception")) is False)
        c, o = run("stepcheck", ".", cwd=os.path.join(root, good))
        case("Run from inside the step folder: finds the fork root and checks that step", f"step check of {good}" in o)
        c, o = run("stepcheck", "6", cwd=os.path.join(root, good, "src", "duties"))
        case("Run from a subfolder with a step number: still finds the step", f"step check of {good}" in o)
    finally:
        shutil.rmtree(root, ignore_errors=True)
    print("# work-checker self-test\n\n| Test | Result |\n| --- | --- |")
    for name, ok in results: print(f"| {name} | {'passed' if ok else 'FAILED'} |")
    badn = sum(1 for _, ok in results if not ok)
    print(f"\n{len(results) - badn} of {len(results)} tests passed." + (" Don't trust the code half until this is fixed." if badn else ""))
    sys.exit(1 if badn else 0)

def main():
    ap = argparse.ArgumentParser(description="work-checker for Build Serverless Ambient AI Workers: rule-based checks, no AI.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    def common(p): p.add_argument("--save", help="also save the report as this Markdown file")
    p = sub.add_parser("stepcheck"); p.add_argument("step"); p.add_argument("--run", action="store_true", help="also run the typecheck, tests, evals from recorded answers and the architecture check")
    p.add_argument("--live", action="store_true", help="also open this step's deployed Workers from NOTES.md, without signing in")
    p.add_argument("--url", action="append", help="with --live: a Worker URL to open instead of those in NOTES.md (repeatable)")
    p.add_argument("--mcp", help="with --live: the worker's MCP endpoint to call instead of the /mcp URL in NOTES.md"); common(p); p.set_defaults(f=cmd_stepcheck)
    p = sub.add_parser("secrets"); p.add_argument("folder"); common(p); p.set_defaults(f=cmd_secrets)
    p = sub.add_parser("rules"); p.add_argument("step"); common(p); p.set_defaults(f=cmd_rules)
    p = sub.add_parser("selftest"); p.set_defaults(f=cmd_selftest)
    a = ap.parse_args()
    # Claude often runs from inside the step folder: work from the fork's root, whatever the folder.
    root = fork_root(os.getcwd())
    if root and a.cmd != "selftest":
        if getattr(a, "save", None): a.save = os.path.abspath(a.save)
        for k in ("step", "folder"):
            v = getattr(a, k, None)
            if v and os.path.isdir(v): setattr(a, k, os.path.relpath(os.path.abspath(v), root))
        os.chdir(root)
    a.f(a)

if __name__ == "__main__":
    main()
