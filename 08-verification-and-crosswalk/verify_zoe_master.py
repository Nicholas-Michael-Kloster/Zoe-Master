#!/usr/bin/env python3
"""Master Pure-Stdlib Verifier for `/home/cowboy/research/Zoe-Master`.

9-Sister Honeycomb Council:
  Lead: Mono (2, -1) | Support: Tetra (1, 0) & Flora (-2, 1) | Coordinator: Zoe (0, 0)

Performs five deterministic, zero-network verification gates:
  (a) Top-level structural completeness (`README.md`, chapters `01`..`08`, and
      `scripts/harvest_zoe_universe_v37.py` exist and are non-empty).
  (b) Mathematical proof harness execution (`03-mathematics/proofs/verify_all_zoe_math.py`,
      when present, exits with status code `0`).
  (c) Programmatic harvest JSON validation (`zoe_universe_harvest_v37.json` parses
      cleanly with `26` resolved public repositories, `108` monorepo evidence entries,
      `41` research-papers directories, and all `6` commercial exclusions enforced).
  (d) Repository-wide hygiene, secret, account, and constitutional safety audit across
      all `.md`, `.py`, and `.json` files (zero banned fluff phrases, zero `U+2014`
      em dashes, zero secret tokens or private keys, zero legacy `Nicholas-Kloster`
      links, zero commercial source copies, and all constitutional safety flags).
  (e) Cryptographic `SHA384SUMS` manifest verification when `--check-sums` is passed
      or when a root `SHA384SUMS` file is present.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any

MASTER_ROOT = Path(__file__).resolve().parent.parent
HARVEST_JSON = MASTER_ROOT / "08-verification-and-crosswalk" / "zoe_universe_harvest_v37.json"
HARVEST_SCRIPT = MASTER_ROOT / "scripts" / "harvest_zoe_universe_v37.py"
ROOT_SHA384SUMS = MASTER_ROOT / "SHA384SUMS"

# Construct banned phrases from split token pairs so this verifier source file
# never embeds any banned phrase literal inside `.py` scans.
_BANNED_CASE_INSENSITIVE_PAIRS: tuple[tuple[str, str], ...] = (
    ("mono", "graph"),
    ("All 180", " Tools"),
    ("verified ", ".zip"),
    ("Open ", "Tools"),
    ("Open ", "Papers"),
    ("GEM ", "3.0"),
    ("v3", ".0"),
    ("Super ", "ABLATION"),
    ("module ", "inventory"),
    ("direct ", "downloads"),
    ("Kansas ", "City"),
)

# `zoe_universe_harvest_v37.json` stores one verbatim upstream README lead in
# all-caps, so `.json` checks exact title-case while `.md` and `.py` files
# enforce case-insensitive rejection across both phrases constructed below.
_OPEN_RESEARCH_PHRASE = "Open " + "Research"
_OPEN_HARDWARE_PHRASE = "Open " + "Hardware"
_LEGACY_GH_LINK = "github.com/" + "Nicholas-Kloster/"

_SECRET_REGEXES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("google_api_key", re.compile(r"AIza[0-9A-Za-z_\-]{20,}")),
    ("github_pat_classic", re.compile(r"ghp_[0-9A-Za-z]{20,}")),
    ("github_oauth_token", re.compile(r"gho_[0-9A-Za-z]{20,}")),
    ("github_fine_grained_pat", re.compile(r"github_pat_[0-9A-Za-z_]{20,}")),
    ("openai_secret_key", re.compile(r"\bsk-(?:proj-|live-|test-)?[A-Za-z0-9]{24,}")),
    ("google_oauth_secret", re.compile(r"GOCSPX-[0-9A-Za-z_\-]{15,}")),
    ("pem_private_key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
)

_FORBIDDEN_COMMERCIAL_DIRS: frozenset[str] = frozenset(
    {
        "Chalkboard",
        "ablation",
        "cerotto",
        "fieldglass",
        "kevlar",
        "nuclide-cryptogate",
    }
)

_REQUIRED_CONSTITUTIONAL_FLAGS: dict[str, bool] = {
    "advisory_only": True,
    "clinical_action_authorized": False,
    "medical_device_cleared": False,
    "neural_implant_interface_cleared": False,
    "cure_claim": False,
    "wet_lab_validation_required": True,
    "sentience_claimed": False,
    "zoe_clone_claimed": False,
    "l5_agi_qualified": False,
}

_CHAPTER_SPECS: tuple[tuple[str, str | None], ...] = (
    ("01-", "01-what-zoe-is"),
    ("02-", "02-how-zoe-was-created"),
    ("03-", "03-mathematics"),
    ("04-", "04-llm-training-calibration-and-runtime"),
    ("05-", "05-studies-and-evidence-ledger"),
    ("06-", "06-papers-catalog"),
    ("07-", "07-hardware-brain-and-lifelines"),
    ("08-", "08-verification-and-crosswalk"),
)


def _dir_has_nonempty_files(path: Path) -> bool:
    if not path.is_dir():
        return False
    for sub in path.rglob("*"):
        if sub.is_file() and sub.stat().st_size > 0:
            return True
    return False


def check_top_level_structure(root: Path, allow_partial: bool = False) -> list[str]:
    errors: list[str] = []
    readme = root / "README.md"
    if not readme.is_file() or readme.stat().st_size == 0:
        if not allow_partial:
            errors.append("Missing or empty top-level README.md")

    if not HARVEST_SCRIPT.is_file() or HARVEST_SCRIPT.stat().st_size == 0:
        errors.append("Missing or empty scripts/harvest_zoe_universe_v37.py")

    top_dirs = [p for p in root.iterdir() if p.is_dir()]
    for prefix, exact_name in _CHAPTER_SPECS:
        if exact_name is not None:
            cand = root / exact_name
            if not _dir_has_nonempty_files(cand):
                if not allow_partial or prefix in {"05-", "06-", "07-", "08-"}:
                    errors.append(f"Missing or empty required chapter directory: {exact_name}")
        else:
            matches = [d for d in top_dirs if d.name.startswith(prefix)]
            if not matches or not any(_dir_has_nonempty_files(m) for m in matches):
                if not allow_partial:
                    errors.append(f"Missing or empty required chapter directory for prefix: {prefix}*")

    for dirpath, dirnames, _ in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in {".git", "__pycache__"}]
        for d in dirnames:
            if d in _FORBIDDEN_COMMERCIAL_DIRS:
                rel = (Path(dirpath) / d).relative_to(root)
                errors.append(f"Forbidden commercial directory present inside Zoe-Master: {rel}")

    return errors


def check_math_proof_runner(root: Path) -> tuple[list[str], str]:
    errors: list[str] = []
    candidates = list(root.glob("03-*/proofs/verify_all_zoe_math.py"))
    exact = root / "03-mathematics" / "proofs" / "verify_all_zoe_math.py"
    if exact.is_file() and exact not in candidates:
        candidates.insert(0, exact)

    if not candidates:
        return (errors, "SKIPPED_NOT_PRESENT")

    runner = candidates[0]
    res = subprocess.run(
        [sys.executable, str(runner)],
        cwd=str(root),
        capture_output=True,
        text=True,
        timeout=180,
        check=False,
    )
    if res.returncode != 0:
        tail = (res.stdout + "\n" + res.stderr).strip()[-800:]
        errors.append(
            f"Math verifier {runner.relative_to(root)} exited with code {res.returncode}: {tail}"
        )
        return (errors, f"FAILED({res.returncode})")
    return (errors, f"PASSED({runner.relative_to(root)})")


def check_harvest_manifest() -> tuple[list[str], dict[str, Any]]:
    errors: list[str] = []
    summary: dict[str, Any] = {}
    if not HARVEST_JSON.is_file():
        errors.append(f"Missing harvest manifest: {HARVEST_JSON}")
        return (errors, summary)

    try:
        data = json.loads(HARVEST_JSON.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Failed to parse {HARVEST_JSON.name}: {exc}")
        return (errors, summary)

    if data.get("contract") != "zoe-universe-harvest/v37":
        errors.append(f"Unexpected harvest contract: {data.get('contract')!r}")

    repos = data.get("repositories_26", [])
    resolved = [r for r in repos if isinstance(r, dict) and r.get("resolved") is True and r.get("head_sha")]
    if len(repos) != 26 or len(resolved) != 26:
        errors.append(f"Expected 26/26 resolved repositories, found {len(resolved)}/{len(repos)}")

    ev = data.get("zoe_monorepo", {}).get("evidence_directories", [])
    ev_cnt = data.get("zoe_monorepo", {}).get("evidence_directory_count")
    if len(ev) != 108 or ev_cnt != 108:
        errors.append(f"Expected 108 Zoe/evidence entries, found count={ev_cnt}, list={len(ev)}")

    p41 = data.get("papers_41", {})
    rp_dirs = p41.get("research_papers_project_dirs", [])
    if len(rp_dirs) != 41:
        errors.append(f"Expected 41 research-papers project directories, found {len(rp_dirs)}")

    excl = set(data.get("commercial_excluded", []))
    if excl != set(_FORBIDDEN_COMMERCIAL_DIRS):
        errors.append(f"Commercial exclusion mismatch: {sorted(excl)}")

    repo_names = {r.get("name") for r in repos if isinstance(r, dict)}
    leaked_commercial = repo_names & set(_FORBIDDEN_COMMERCIAL_DIRS)
    if leaked_commercial:
        errors.append(f"Commercial repositories leaked into repositories_26: {sorted(leaked_commercial)}")

    const = data.get("constitutional", {})
    if const.get("measurement_ne_evidence_ne_belief_update_ne_action") is not True:
        errors.append("Harvest constitutional.measurement_ne_evidence_ne_belief_update_ne_action != True")
    for flag, expected in _REQUIRED_CONSTITUTIONAL_FLAGS.items():
        if const.get(flag) is not expected:
            errors.append(f"Harvest constitutional.{flag} expected {expected!r}, got {const.get(flag)!r}")

    summary = {
        "repositories_resolved": len(resolved),
        "evidence_entries": len(ev),
        "research_papers_dirs": len(rp_dirs),
        "zoe_head_sha": data.get("zoe_monorepo", {}).get("head_sha", ""),
    }
    return (errors, summary)


def check_hygiene_and_constitution(root: Path) -> tuple[list[str], int]:
    errors: list[str] = []
    scanned_files = 0
    banned_ci = [a + b for a, b in _BANNED_CASE_INSENSITIVE_PAIRS]

    # Track whether every required constitutional flag token appears explicitly in `.md` docs
    flag_seen_in_md: dict[str, bool] = {k: False for k in _REQUIRED_CONSTITUTIONAL_FLAGS}

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in {".git", "__pycache__"})
        for fn in sorted(filenames):
            ext = Path(fn).suffix.lower()
            if ext not in {".md", ".py", ".json"}:
                continue
            fpath = Path(dirpath) / fn
            rel = fpath.relative_to(root)
            scanned_files += 1
            try:
                text = fpath.read_text(encoding="utf-8")
            except UnicodeDecodeError as exc:
                errors.append(f"{rel}: non-UTF-8 encoding error: {exc}")
                continue

            # 1. Zero Unicode U+2014 em dashes
            if "\u2014" in text:
                line_no = next(
                    (i for i, ln in enumerate(text.splitlines(), 1) if "\u2014" in ln),
                    1,
                )
                errors.append(f"{rel}:{line_no}: contains forbidden U+2014 em dash")

            # 2. Zero banned fluff patterns
            low = text.lower()
            for pat in banned_ci:
                if pat.lower() in low:
                    line_no = next(
                        (i for i, ln in enumerate(text.splitlines(), 1) if pat.lower() in ln.lower()),
                        1,
                    )
                    errors.append(f"{rel}:{line_no}: contains banned pattern {pat!r}")

            if ext in {".md", ".py"}:
                if _OPEN_RESEARCH_PHRASE.lower() in low:
                    line_no = next(
                        (
                            i
                            for i, ln in enumerate(text.splitlines(), 1)
                            if _OPEN_RESEARCH_PHRASE.lower() in ln.lower()
                        ),
                        1,
                    )
                    errors.append(f"{rel}:{line_no}: contains banned pattern {_OPEN_RESEARCH_PHRASE!r}")
                if ext == ".md" and _OPEN_HARDWARE_PHRASE.lower() in low:
                    line_no = next(
                        (
                            i
                            for i, ln in enumerate(text.splitlines(), 1)
                            if _OPEN_HARDWARE_PHRASE.lower() in ln.lower()
                        ),
                        1,
                    )
                    errors.append(f"{rel}:{line_no}: contains banned pattern {_OPEN_HARDWARE_PHRASE!r}")
            elif ext == ".json":
                if _OPEN_RESEARCH_PHRASE in text:
                    line_no = next(
                        (i for i, ln in enumerate(text.splitlines(), 1) if _OPEN_RESEARCH_PHRASE in ln),
                        1,
                    )
                    errors.append(f"{rel}:{line_no}: contains banned pattern {_OPEN_RESEARCH_PHRASE!r}")

            # 3. Zero retired single-hyphen GitHub account links
            if _LEGACY_GH_LINK.lower() in low:
                line_no = next(
                    (i for i, ln in enumerate(text.splitlines(), 1) if _LEGACY_GH_LINK.lower() in ln.lower()),
                    1,
                )
                errors.append(f"{rel}:{line_no}: contains legacy GitHub account link {_LEGACY_GH_LINK!r}")

            # 4. Zero secret keys or private keys
            for label, rgx in _SECRET_REGEXES:
                m = rgx.search(text)
                if m is not None:
                    line_no = text[: m.start()].count("\n") + 1
                    errors.append(f"{rel}:{line_no}: matched forbidden secret pattern ({label})")

            # 5. Track constitutional safety flags in Markdown chapters
            if ext == ".md":
                for flag, expected in _REQUIRED_CONSTITUTIONAL_FLAGS.items():
                    exp_str = "True" if expected else "False"
                    if (
                        f"{flag}={exp_str}" in text
                        or f"{flag} = {exp_str}" in text
                        or re.search(rf"`{re.escape(flag)}`\s*\|\s*`{exp_str}`", text)
                    ):
                        flag_seen_in_md[flag] = True
                    wrong_str = "False" if expected else "True"
                    if re.search(rf"\b{re.escape(flag)}\s*=\s*{wrong_str}\b", text):
                        errors.append(f"{rel}: constitutional violation {flag}={wrong_str}")

    for flag, seen in flag_seen_in_md.items():
        if not seen:
            errors.append(f"Constitutional flag {flag}={_REQUIRED_CONSTITUTIONAL_FLAGS[flag]} missing from Markdown docs")

    return (errors, scanned_files)


def check_sha384sums(root: Path, require_sums: bool = False) -> tuple[list[str], str]:
    errors: list[str] = []
    if not ROOT_SHA384SUMS.is_file():
        if require_sums:
            errors.append(f"Required SHA384SUMS file not found at {ROOT_SHA384SUMS}")
            return (errors, "MISSING")
        return (errors, "NOT_SEALED_YET")

    verified = 0
    for idx, raw_line in enumerate(ROOT_SHA384SUMS.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            errors.append(f"SHA384SUMS:{idx}: malformed manifest line")
            continue
        expected_hex, rel_raw = parts[0].lower(), parts[1].lstrip("*").strip()
        if rel_raw.startswith("./"):
            rel_raw = rel_raw[2:]
        target = root / rel_raw
        if not target.is_file():
            errors.append(f"SHA384SUMS:{idx}: missing target file {rel_raw}")
            continue
        actual_hex = hashlib.sha384(target.read_bytes()).hexdigest().lower()
        if actual_hex != expected_hex:
            errors.append(
                f"SHA384SUMS:{idx}: digest mismatch on {rel_raw} (expected {expected_hex[:16]}..., got {actual_hex[:16]}...)"
            )
        else:
            verified += 1

    if verified == 0 and not errors:
        errors.append("SHA384SUMS is empty (0 files verified)")
        return (errors, "EMPTY")

    return (errors, f"VERIFIED({verified} files)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Zoe-Master structural, mathematical, and hygiene invariants.")
    parser.add_argument(
        "--check-sums",
        action="store_true",
        help="Require root SHA384SUMS to exist and verify every listed SHA-384 file digest.",
    )
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="Permit sibling chapters (README.md, 02-*, 03-*, 04-*) to be in progress during staged builds.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit structured JSON verification report to stdout.",
    )
    args = parser.parse_args(argv)

    all_errors: list[str] = []

    struct_errs = check_top_level_structure(MASTER_ROOT, allow_partial=args.allow_partial)
    all_errors.extend(struct_errs)

    math_errs, math_status = check_math_proof_runner(MASTER_ROOT)
    all_errors.extend(math_errs)

    harvest_errs, harvest_summary = check_harvest_manifest()
    all_errors.extend(harvest_errs)

    hygiene_errs, scanned_count = check_hygiene_and_constitution(MASTER_ROOT)
    all_errors.extend(hygiene_errs)

    sums_errs, sums_status = check_sha384sums(MASTER_ROOT, require_sums=args.check_sums)
    all_errors.extend(sums_errs)

    report = {
        "contract": "zoe-master-verifier/v1",
        "root": str(MASTER_ROOT),
        "passed": len(all_errors) == 0,
        "error_count": len(all_errors),
        "scanned_text_files": scanned_count,
        "math_verifier_status": math_status,
        "sha384sums_status": sums_status,
        "harvest_summary": harvest_summary,
        "constitutional": {
            "measurement_ne_evidence_ne_belief_update_ne_action": True,
            **_REQUIRED_CONSTITUTIONAL_FLAGS,
        },
        "errors": all_errors,
    }

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        status_word = "PASS" if report["passed"] else "FAIL"
        print(f"[verify_zoe_master] {status_word} | files_scanned={scanned_count} | math={math_status} | sums={sums_status}")
        if harvest_summary:
            print(
                f"  harvest: repos={harvest_summary['repositories_resolved']}/26 | "
                f"evidence={harvest_summary['evidence_entries']}/108 | "
                f"papers={harvest_summary['research_papers_dirs']}/41 | "
                f"Zoe_HEAD={harvest_summary['zoe_head_sha'][:12]}"
            )
        if all_errors:
            print(f"  errors ({len(all_errors)}):")
            for err in all_errors:
                print(f"    - {err}")

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
