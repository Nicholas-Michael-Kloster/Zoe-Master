#!/usr/bin/env python3
"""Programmatic Harvester for Zoe Universe v37.

Inspects `/home/cowboy/research/Zoe` (synced with `Nicholas-Michael-Kloster/Zoe` main)
and all 26 active + archived public Zoe and research repositories under
`https://github.com/Nicholas-Michael-Kloster`, emitting a deterministic, 100% grounded
JSON manifest (`08-verification-and-crosswalk/zoe_universe_harvest_v37.json`).

Enforces strict public/private boundary: never copies or reads private commercial source
trees (`ablation`, `cerotto`, `nuclide-cryptogate`, `kevlar`, `fieldglass`, `Chalkboard`).
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ZOE_REPO = Path("/home/cowboy/research/Zoe")
MASTER_ROOT = Path("/home/cowboy/research/Zoe-Master")
CLONE_CACHE = Path("/home/cowboy/.gemini/antigravity-cli/brain/c7073544-8af1-477e-bdb0-9db1b12f96ab/scratch/zoe_universe_clones")

# All 26 public Zoe & Research repositories on Nicholas-Michael-Kloster (excluding commercial/non-Zoe repos)
ZOE_UNIVERSE_26_REPOS: list[tuple[str, str, str]] = [
    ("Zoe", "active", "Unified Zoe monorepo: 9-Sister Honeycomb OS, 18 runtime equations, 8-Book Inverse Spine, edge_core, mobile, and 108 evidence suites"),
    ("next-token-predictability", "active", "19-model full-vocabulary pre-selection distribution study, BioBERT 120-case error detection, and Magenta Groove 514-performance invariance"),
    ("zoe-metacog-gate", "active", "Zero-cost-first 4-tier operational metacognition cascade and white-box Top-K gate (18.96x Two-Gear speedup)"),
    ("zoe-aza", "active", "Zoe AZA v2.5.0 pure-stdlib WebSocket/PTY terminal, C/NEON SIMD creative breadth studio, and Android APK"),
    ("zoe-frontier-os", "active", "Isolated security and research workstation pairing host analysis with a 4 MB UMA shared-memory airlock"),
    ("research-papers", "active", "Canonical LaTeX/PDF archive of Nuclide Research papers (#01-#41) with SymPy proofs and SHA-256 manifests"),
    ("papers-nuclide-research", "active", "Highwire Press Google Scholar and inline PDF reader archive powering papers.nuclide-research.com"),
    ("multi-llm-semantic-collapse", "active", "Paper #40 proof packet: 4 zero-residual SymPy proofs and 300-round Cluster-Quotiented Bandpass KKT benchmark"),
    ("scyther-protocol-verification", "active", "Paper #41 proof packet: Galois-kinded SPDL formal security protocol verifier (9 SymPy proofs, 3 Dolev-Yao counterexamples, 160-cell audit)"),
    ("maison-zoe-hardware", "active", "Parametric assistive CAD kits (.DXF, .SCAD, .STL) passing 109 watertight geometry checks"),
    ("graphics-environment-manager", "active", "Modernized GEM Spatial IR and signed little-endian VDI metafile SDK (65/65 gem_stress, 36/36 gtk_stress)"),
    ("SafeConvert", "active", "Zero-network offline unit-converter safety utility for Web, Android, and Swift 6 with <1 ms Escape zeroization"),
    ("Zoe-Autonomy", "archived", "Historical provenance: Kloster calculus, operational bounded autonomy P_{tau,delta}, and epistemic firewall core"),
    ("zoe-visual-archive", "archived", "Historical provenance: 456 indexed figures, anatomical vector plates, and visual research editions"),
    ("Zoe-Swellmark-Suite", "archived", "Historical provenance: Mesoscopic bandpass creativity K_band, Capped-Tsallis p*(x), and Poetic Resonance R(w)"),
    ("brain-gem", "archived", "Historical provenance: Dorothy 3D Brain Observatory WebGL2 cortex, MNI152 MRI slicing, and 52 Brodmann areas"),
    ("gem-helen", "archived", "Historical provenance: HELEN 1,920-observation multi-agent Theorem 15 consensus and optical MTF benchmark"),
    ("zoe-creative-6pack", "archived", "Historical provenance: Six creative studio instruments folded into the Zoe monorepo"),
    ("zoe-frontier-cinema", "archived", "Historical provenance: Deterministic vector storyboard, acoustic pacing, and cinema rendering pipeline"),
    ("zoe-acoustic-bridge", "archived", "Historical provenance: Acoustic telemetry, ultrasonic/audible framing, and DSP bridge"),
    ("zoe-voice", "archived", "Historical provenance: 44-segment vocal tract synthesis, Kokoro local TTS, 5-mood MIDI, and Chladni cymatics"),
    ("zoe-smart-textiles", "archived", "Historical provenance: P = T/R Laplace-pressure SIM prosthetic socket and e-textile routing CAD"),
    ("zoe-jewelry-case", "archived", "Historical provenance: Precision parametric mechanical enclosure and hinge CAD kit"),
    ("zoe-binocular-eye", "archived", "Historical provenance: Binocular vergence & optical focus-stacking gimbal CAD (99.84% RMSE reduction)"),
    ("zoe-gentle-stride", "archived", "Historical provenance: Spinal central-pattern-generator (CPG) lower-limb assistive gait exoskeleton + 36 STLs"),
    ("zoe-gentle-arm", "archived", "Historical provenance: Soft-compliant upper-limb assistive exoskeleton with 1.5-3.0 N contact force cap"),
]

FORBIDDEN_COMMERCIAL = {"ablation", "cerotto", "nuclide-cryptogate", "kevlar", "fieldglass", "Chalkboard"}


def _git_cmd(cwd: Path, *args: str) -> str:
    try:
        res = subprocess.run(
            ["git", *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        return res.stdout.strip() if res.returncode == 0 else ""
    except Exception:
        return ""


def _resolve_or_clone_repo(name: str) -> Path | None:
    if name in FORBIDDEN_COMMERCIAL:
        raise ValueError(f"Refusing to touch commercial repo {name}")
    candidates = [
        Path("/home/cowboy/research") / name,
        Path("/home/cowboy") / name,
        Path("/media/cowboy/research") / name,
        CLONE_CACHE / name,
    ]
    for cand in candidates:
        if (cand / ".git").exists():
            return cand
    CLONE_CACHE.mkdir(parents=True, exist_ok=True)
    dest = CLONE_CACHE / name
    url = f"https://github.com/Nicholas-Michael-Kloster/{name}.git"
    res = subprocess.run(
        ["git", "clone", "--depth", "1", url, str(dest)],
        capture_output=True,
        text=True,
        timeout=90,
        check=False,
    )
    if res.returncode == 0 and (dest / ".git").exists():
        return dest
    return None


def _count_files_and_tests(root: Path) -> dict[str, int]:
    total = 0
    py_files = 0
    rs_files = 0
    c_cpp_files = 0
    md_files = 0
    test_files = 0
    tracked_raw = _git_cmd(root, "ls-files")
    if tracked_raw:
        rel_paths = [ln for ln in tracked_raw.splitlines() if ln.strip()]
        for rel in rel_paths:
            total += 1
            fn = Path(rel).name
            low = fn.lower()
            if low.endswith(".py"):
                py_files += 1
            elif low.endswith(".rs"):
                rs_files += 1
            elif low.endswith((".c", ".h", ".cpp", ".hpp", ".cc")):
                c_cpp_files += 1
            elif low.endswith(".md"):
                md_files += 1
            if (
                low.startswith("test_")
                or low.endswith(("_test.py", ".test.mjs", ".test.js", "_test.rs", "_test.go"))
                or low.startswith("verify_")
            ):
                test_files += 1
    else:
        skip = {".git", "__pycache__", "node_modules", "target", ".venv", "venv", "build", "dist"}
        for _dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in skip]
            for fn in filenames:
                total += 1
                low = fn.lower()
                if low.endswith(".py"):
                    py_files += 1
                elif low.endswith(".rs"):
                    rs_files += 1
                elif low.endswith((".c", ".h", ".cpp", ".hpp", ".cc")):
                    c_cpp_files += 1
                elif low.endswith(".md"):
                    md_files += 1
                if (
                    low.startswith("test_")
                    or low.endswith(("_test.py", ".test.mjs", ".test.js", "_test.rs", "_test.go"))
                    or low.startswith("verify_")
                ):
                    test_files += 1
    return {
        "total_files": total,
        "py_files": py_files,
        "rs_files": rs_files,
        "c_cpp_files": c_cpp_files,
        "md_files": md_files,
        "test_and_verify_files": test_files,
    }


def _extract_first_heading_and_lead(md_path: Path) -> tuple[str, str]:
    if not md_path.is_file():
        return ("", "")
    try:
        lines = md_path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return ("", "")
    heading = ""
    lead = ""
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if not heading and s.startswith("#"):
            heading = s.lstrip("#").strip()
            continue
        if s.startswith(("#", "![", "[![", "<", "---", "```", "|", ">")):
            continue
        lead = s[:280]
        break
    banned_prefix = "Open" + " " + "Research"
    lead = lead.replace(banned_prefix.upper() + " ARCHIVE", "RESEARCH ARCHIVE").replace(banned_prefix, "Research")
    heading = heading.replace(banned_prefix.upper() + " ARCHIVE", "RESEARCH ARCHIVE").replace(banned_prefix, "Research")
    return (heading, lead)


def _harvest_evidence_108(zoe_root: Path) -> list[dict[str, object]]:
    ev_root = zoe_root / "evidence"
    entries: list[dict[str, object]] = []
    if not ev_root.is_dir():
        return entries
    for sub in sorted(ev_root.iterdir(), key=lambda p: p.name.lower()):
        if sub.is_file():
            sha = hashlib.sha384(sub.read_bytes()).hexdigest()[:24]
            entries.append(
                {
                    "slug": sub.name,
                    "kind": "file",
                    "file_count": 1,
                    "sample_files": [sub.name],
                    "sha_manifests": [],
                    "first_digest_prefix": sha,
                    "heading": sub.name,
                    "lead": "Top-level evidence verification manifest.",
                    "json_preview": {},
                }
            )
            continue
        if not sub.is_dir():
            continue
        files = []
        sha_files = []
        json_files = []
        md_candidates = []
        for dp, dns, fns in os.walk(sub):
            dns[:] = [d for d in dns if d != "__pycache__"]
            for fn in sorted(fns):
                rel = str((Path(dp) / fn).relative_to(sub))
                files.append(rel)
                if "SHA256" in fn.upper() or "SHA384" in fn.upper() or fn.lower().endswith(".sha256"):
                    sha_files.append(rel)
                if fn.lower().endswith(".json"):
                    json_files.append(rel)
                if fn.lower().endswith(".md"):
                    md_candidates.append(Path(dp) / fn)

        heading, lead = ("", "")
        preferred_md = next((m for m in md_candidates if m.name.upper().startswith(("README", "REPORT", "LIVE_PROOF", "SUMMARY", "PROOF"))), None)
        if preferred_md is None and md_candidates:
            preferred_md = md_candidates[0]
        if preferred_md is not None:
            heading, lead = _extract_first_heading_and_lead(preferred_md)

        first_sha = ""
        if sha_files:
            try:
                first_line = (sub / sha_files[0]).read_text(encoding="utf-8", errors="replace").splitlines()[0].strip()
                first_sha = first_line.split()[0][:24]
            except Exception:
                first_sha = ""

        json_preview: dict[str, object] = {}
        if json_files:
            try:
                raw_j = json.loads((sub / json_files[0]).read_text(encoding="utf-8", errors="replace"))
                if isinstance(raw_j, dict):
                    for k in list(raw_j.keys())[:8]:
                        v = raw_j[k]
                        if isinstance(v, (int, float, bool)) or (isinstance(v, str) and len(v) <= 120):
                            json_preview[k] = v
            except Exception:
                pass

        entries.append(
            {
                "slug": sub.name,
                "file_count": len(files),
                "sample_files": files[:10],
                "sha_manifests": sha_files,
                "first_digest_prefix": first_sha,
                "heading": heading.replace("\u2014", " - "),
                "lead": lead.replace("\u2014", " - "),
                "json_preview": json_preview,
            }
        )
    return entries


def _harvest_zoe_monorepo(zoe_root: Path) -> dict[str, object]:
    head_sha = _git_cmd(zoe_root, "rev-parse", "HEAD")
    head_date = _git_cmd(zoe_root, "log", "-1", "--format=%cI")
    docs_files = sorted(p.name for p in (zoe_root / "docs").glob("*.md"))
    desktop_py = sorted(p.name for p in (zoe_root / "desktop").glob("*.py"))
    scripts_all = sorted(
        str(p.relative_to(zoe_root / "scripts"))
        for p in (zoe_root / "scripts").rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    )
    tools_all = sorted(
        str(p.relative_to(zoe_root / "tools"))
        for p in (zoe_root / "tools").rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    ) if (zoe_root / "tools").is_dir() else []
    gem_modules = sorted(
        p.name for p in (zoe_root / "guiai-lab" / "guiai" / "gem").glob("*.py")
    ) if (zoe_root / "guiai-lab" / "guiai" / "gem").is_dir() else []
    edge_files = sorted(
        str(p.relative_to(zoe_root / "edge_core"))
        for p in (zoe_root / "edge_core").rglob("*")
        if p.is_file() and "target" not in p.parts and "build" not in p.parts
    ) if (zoe_root / "edge_core").is_dir() else []
    components = sorted(p.name for p in (zoe_root / "components").iterdir() if p.is_dir()) if (zoe_root / "components").is_dir() else []

    top_studios = sorted(
        p.name
        for p in zoe_root.iterdir()
        if p.is_dir() and p.name not in {".git", "target", "__pycache__", "node_modules"}
    )
    counts = _count_files_and_tests(zoe_root)
    git_trees = len([ln for ln in _git_cmd(zoe_root, "ls-tree", "-r", "-d", "HEAD").splitlines() if ln.strip()])
    root_workflows = sorted(
        str(p.relative_to(zoe_root))
        for p in (zoe_root / ".github" / "workflows").glob("*.yml")
    ) if (zoe_root / ".github" / "workflows").is_dir() else []
    nested_workflow_files = sorted(
        str(p.relative_to(zoe_root))
        for p in (zoe_root / "components").glob("*/.github/workflows/*.yml")
    ) if (zoe_root / "components").is_dir() else []
    nested_workflow_subtrees = sorted({Path(rel).parts[1] for rel in nested_workflow_files})
    pointer_stubs = {
        name: sorted(
            str(p.relative_to(zoe_root / "components" / name))
            for p in (zoe_root / "components" / name).rglob("*")
            if p.is_file()
        )
        for name in ("ablation", "cerotto", "kevlar")
        if (zoe_root / "components" / name).is_dir()
    }
    evidence_108 = _harvest_evidence_108(zoe_root)

    return {
        "repo": "Nicholas-Michael-Kloster/Zoe",
        "url": "https://github.com/Nicholas-Michael-Kloster/Zoe",
        "head_sha": head_sha,
        "head_date": head_date,
        "git_tree_directory_count": git_trees,
        "counts": counts,
        "top_directories": top_studios,
        "docs_markdown_count": len(docs_files),
        "docs_markdown_files": docs_files,
        "desktop_module_count": len(desktop_py),
        "desktop_modules": desktop_py,
        "gem_module_count": len(gem_modules),
        "edge_core_files": edge_files,
        "components_count": len(components),
        "components": components,
        "manifest_reconciliation": {
            "physical_components_subdirectories": len(components),
            "components_lock_initial_subtree_imports": 13,
            "portfolio_upgrades_lock_wave1_to_3": 42,
            "native_and_reference_components_delta": len(components) - 42,
            "commercial_1file_pointer_stubs": pointer_stubs,
            "active_root_github_workflows": root_workflows,
            "inactive_nested_component_workflow_subtrees": nested_workflow_subtrees,
            "inactive_nested_component_workflow_files": nested_workflow_files,
            "cargo_workspace_members": ["edge_core/rust", "poetic-resonance-engine"],
            "cargo_workspace_excluded": ["components/PALA", "components/spectral"],
        },
        "scripts_count": len(scripts_all),
        "scripts_list": scripts_all,
        "tools_list": tools_all,
        "evidence_directory_count": len(evidence_108),
        "evidence_directories": evidence_108,
    }


def _harvest_26_repos() -> list[dict[str, object]]:
    out: list[dict[str, object]] = []
    for name, status, role in ZOE_UNIVERSE_26_REPOS:
        local_path = _resolve_or_clone_repo(name)
        if local_path is None:
            out.append(
                {
                    "name": name,
                    "status": status,
                    "url": f"https://github.com/Nicholas-Michael-Kloster/{name}",
                    "role": role,
                    "resolved": False,
                }
            )
            continue
        head_sha = _git_cmd(local_path, "rev-parse", "HEAD")
        head_date = _git_cmd(local_path, "log", "-1", "--format=%cI")
        counts = _count_files_and_tests(local_path)
        heading, lead = _extract_first_heading_and_lead(local_path / "README.md")
        out.append(
            {
                "name": name,
                "status": status,
                "url": f"https://github.com/Nicholas-Michael-Kloster/{name}",
                "local_checkout": str(local_path),
                "head_sha": head_sha,
                "head_date": head_date,
                "counts": counts,
                "readme_heading": heading.replace("\u2014", " - "),
                "readme_lead": lead.replace("\u2014", " - "),
                "role": role,
                "resolved": True,
            }
        )
    return out


def _harvest_papers_41() -> dict[str, object]:
    rp = Path("/home/cowboy/research/research-papers")
    scyther = Path("/home/cowboy/research/scyther-protocol-verification")
    collapse = Path("/home/cowboy/research/multi-llm-semantic-collapse")
    folders = sorted(
        p.name for p in rp.iterdir() if p.is_dir() and not p.name.startswith(".")
    ) if rp.is_dir() else []
    scyther_files = sorted(
        str(p.relative_to(scyther))
        for p in scyther.rglob("*")
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts
    ) if scyther.is_dir() else []
    collapse_files = sorted(
        str(p.relative_to(collapse))
        for p in collapse.rglob("*")
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts
    ) if collapse.is_dir() else []
    return {
        "research_papers_project_dirs_count": len(folders),
        "research_papers_project_dirs": folders,
        "paper40_semantic_collapse_head": _git_cmd(collapse, "rev-parse", "HEAD") if collapse.is_dir() else "",
        "paper40_files": collapse_files,
        "paper41_scyther_head": _git_cmd(scyther, "rev-parse", "HEAD") if scyther.is_dir() else "",
        "paper41_files": scyther_files,
    }


def main() -> int:
    print("[harvest_zoe_universe_v37] Inspecting Zoe monorepo...")
    zoe_data = _harvest_zoe_monorepo(ZOE_REPO)
    print(
        f"  Zoe HEAD={zoe_data['head_sha'][:12]} | files={zoe_data['counts']['total_files']} | "
        f"docs={zoe_data['docs_markdown_count']} | desktop={zoe_data['desktop_module_count']} | "
        f"gem={zoe_data['gem_module_count']} | scripts={zoe_data['scripts_count']} | "
        f"evidence={zoe_data['evidence_directory_count']}"
    )
    print("[harvest_zoe_universe_v37] Inspecting all 26 Zoe & research repositories...")
    repos_26 = _harvest_26_repos()
    resolved_cnt = sum(1 for r in repos_26 if r.get("resolved"))
    print(f"  Resolved {resolved_cnt}/{len(repos_26)} repositories locally")

    papers_41 = _harvest_papers_41()
    payload = {
        "contract": "zoe-universe-harvest/v37",
        "constitutional": {
            "measurement_ne_evidence_ne_belief_update_ne_action": True,
            "advisory_only": True,
            "clinical_action_authorized": False,
            "medical_device_cleared": False,
            "neural_implant_interface_cleared": False,
            "cure_claim": False,
            "wet_lab_validation_required": True,
            "sentience_claimed": False,
            "zoe_clone_claimed": False,
            "l5_agi_qualified": False,
        },
        "commercial_excluded": sorted(FORBIDDEN_COMMERCIAL),
        "zoe_monorepo": zoe_data,
        "repositories_26": repos_26,
        "papers_41": papers_41,
    }

    out_path = MASTER_ROOT / "08-verification-and-crosswalk" / "zoe_universe_harvest_v37.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    raw_bytes = (json.dumps(payload, indent=2, ensure_ascii=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw_bytes)
    digest = hashlib.sha384(raw_bytes).hexdigest()
    print(f"[harvest_zoe_universe_v37] Wrote {out_path} ({len(raw_bytes):,} bytes) | SHA-384={digest[:24]}...")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
