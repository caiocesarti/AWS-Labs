"""Deterministic DevSecOps & Documentation Governance Validator for AWS-Labs.

Enforces repository standards without external dependencies:
  1. Forbidden file extensions & empty directories
  2. Domain and lab directory naming conventions (NN-english-kebab-case)
  3. Canonical bilingual README contract (PT/EN H2 structure & parity)
  4. Accessibility (alt attributes on all <img> tags)
  5. Local link integrity, orphan asset detection, image format & size limits
  6. Root README catalog & badge synchronization (replaces bot auto-push)
  7. UTF-8 / LF line endings and JSON syntax validation
  8. AWS Security Leak Guard (Account IDs, Access Keys, real endpoints)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
LABS_DIR = ROOT / "labs"

DOMAIN_RE = re.compile(r"^\d+-[a-z0-9-]+$")
LAB_RE = re.compile(r"^\d{2}-[a-z0-9-]+$")

CANONICAL_H2_PT = [
    "🚀 Resumo",
    "💼 Caso de Uso Real",
    "🎯 Objetivos de Aprendizado",
    "🛠️ Serviços AWS Utilizados",
    "🏗️ Arquitetura da Solução",
    "🔒 Segurança & Well-Architected",
    "🖥️ Etapas do Laboratório",
    "📸 Evidências de Execução",
    "💡 Principais Aprendizados",
    "💰 Consciência de Custos & Limpeza",
    "🔗 Referências",
    "🏷️ Competências Demonstradas",
]

CANONICAL_H2_EN = [
    "🚀 Summary",
    "💼 Real-World Use Case",
    "🎯 Learning Objectives",
    "🛠️ AWS Services Used",
    "🏗️ Solution Architecture",
    "🔒 Security & Well-Architected",
    "🖥️ Lab Steps",
    "📸 Execution Evidence",
    "💡 Key Learnings",
    "💰 Cost Awareness & Cleanup",
    "🔗 References",
    "🏷️ Competencies Demonstrated",
]

VALID_LEVELS_PT = {"🟢 Fundamental", "🟡 Intermediário", "🔴 Avançado"}
VALID_LEVELS_EN = {"🟢 Foundational", "🟡 Intermediate", "🔴 Advanced"}

FORBIDDEN_EXTS = {".lnk", ".pdf", ".pem", ".ppk", ".key", ".tfstate", ".backup"}
TEXT_EXTS = {
    ".md",
    ".py",
    ".sh",
    ".json",
    ".jsonc",
    ".js",
    ".mjs",
    ".html",
    ".css",
    ".yml",
    ".yaml",
    ".toml",
    ".tf",
    ".txt",
}

MAX_IMAGE_KB = 500
MAX_SOCIAL_PREVIEW_KB = 600

AKIA_RE = re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")
ARN_ACCT_RE = re.compile(r"arn:aws:[a-z0-9-]+:[a-z0-9-]*:(\d{12}):")
APIGW_RE = re.compile(
    r"https://[a-z0-9]+\.execute-api\.[a-z0-9-]+\.amazonaws\.com[^\s\)\"'`<>]*"
)
CF_RE = re.compile(r"https?://[a-z0-9]+\.cloudfront\.net[^\s\)\"'`<>]*")
EB_RE = re.compile(r"https?://[a-z0-9.-]+\.elasticbeanstalk\.com[^\s\)\"'`<>]*")
PROSE_LOOP_RE = re.compile(
    r"\*\((?:Cleaned|Removed adverbs)\)\*|\b(?:[a-z]+ly\s+){3,}[a-z]+ly\b",
    re.IGNORECASE,
)

SAFE_ACCOUNTS = {"123456789012", "000000000000", "111111111111"}
PLACEHOLDER_TOKENS = (
    "<",
    "example",
    "your-",
    "your_",
    "seu-",
    "sua_",
    "xxxxx",
    "abcde",
    "d111111",
    "api-id",
    "**********",
)


class AuditReport:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def is_placeholder(value: str) -> bool:
    low = value.lower()
    return any(tok in low for tok in PLACEHOLDER_TOKENS)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def check_repo_hygiene(report: AuditReport) -> None:
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or "node_modules" in path.parts or ".terraform" in path.parts:
            continue
        if path.is_dir():
            if path.parts[len(ROOT.parts)] in {"labs", "iac"} and not any(
                path.iterdir()
            ):
                report.error(f"[HYGIENE] Empty directory found: {rel(path)}")
            continue

        ext = path.suffix.lower()
        if ext in FORBIDDEN_EXTS:
            report.error(f"[SECURITY] Forbidden file type in repo: {rel(path)}")

        if ext in TEXT_EXTS:
            raw = path.read_bytes()
            if b"\r\n" in raw:
                report.error(f"[EOL] CRLF line endings detected (LF required): {rel(path)}")
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                report.error(f"[ENCODING] Invalid UTF-8 in {rel(path)}: {exc}")
                continue

            if ext == ".json":
                try:
                    json.loads(text)
                except json.JSONDecodeError as exc:
                    report.error(f"[JSON] Invalid JSON in {rel(path)}: {exc}")

            # AWS Security Leak Guard (skip self & gitleaks allowlist)
            rpath = rel(path)
            if rpath not in {"scripts/validate_repo.py", ".gitleaks.toml"}:
                if AKIA_RE.search(text):
                    report.error(f"[LEAK] AWS Access Key pattern detected in {rpath}")
                for m in ARN_ACCT_RE.finditer(text):
                    if m.group(1) not in SAFE_ACCOUNTS:
                        report.error(
                            f"[LEAK] Real AWS Account ID ({m.group(1)}) in {rpath}"
                        )
                for label, pattern in (
                    ("API Gateway URL", APIGW_RE),
                    ("CloudFront URL", CF_RE),
                    ("Elastic Beanstalk URL", EB_RE),
                ):
                    for m in pattern.finditer(text):
                        if not is_placeholder(m.group(0)):
                            report.error(
                                f"[LEAK] Hardcoded {label} ({m.group(0)}) in {rpath}"
                            )

        # Asset size check
        if ext in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}:
            size_kb = path.stat().st_size / 1024.0
            limit = (
                MAX_SOCIAL_PREVIEW_KB
                if path.name == "social-preview.png"
                else MAX_IMAGE_KB
            )
            if size_kb > limit:
                report.error(
                    f"[ASSET] Image exceeds {limit} KB ({size_kb:.1f} KB): {rel(path)}"
                )
            if ext in {".png", ".jpg", ".jpeg"} and "labs" in path.parts:
                report.error(
                    f"[ASSET] Unoptimized raster image in labs (convert to .webp): {rel(path)}"
                )


def check_markdown_images_and_links(
    md_path: Path, text: str, report: AuditReport
) -> set[str]:
    referenced: set[str] = set()
    base_dir = md_path.parent
    rpath = rel(md_path)

    # Strip fenced code blocks and inline code spans before scanning HTML <img> tags
    text_no_code = re.sub(r"```[\s\S]*?```", "", text)
    text_no_code = re.sub(r"`[^`\n]+`", "", text_no_code)

    # Check HTML <img> tags for alt attribute & valid src (handles > inside quoted attrs)
    for tag in re.findall(r"""<img\b(?:[^>"']|"[^"]*"|'[^']*')*>""", text_no_code, re.IGNORECASE):
        if not re.search(r'\balt\s*=\s*["\'][^"\']+["\']', tag, re.IGNORECASE):
            report.error(f"[A11Y] <img> missing non-empty alt attribute in {rpath}")
        src_m = re.search(r'\bsrc\s*=\s*["\']([^"\']+)["\']', tag, re.IGNORECASE)
        if src_m:
            ref = src_m.group(1)
            if not ref.startswith(("http://", "https://", "#")):
                clean = unquote(ref.split("?")[0].split("#")[0]).lstrip("./")
                referenced.add(clean.replace("\\", "/").lower())
                if not (base_dir / clean).resolve().exists():
                    report.error(f"[LINK] Broken image src '{ref}' in {rpath}")

    # Check Markdown images
    for alt_text, ref in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", text):
        parsed = urlparse(ref)
        if not alt_text.strip() and parsed.hostname != "img.shields.io":
            report.error(f"[A11Y] Markdown image missing alt text in {rpath}: {ref}")
        if not ref.startswith(("http://", "https://", "#")):
            clean = unquote(ref.split("?")[0].split("#")[0]).lstrip("./")
            referenced.add(clean.replace("\\", "/").lower())
            if not (base_dir / clean).resolve().exists():
                report.error(f"[LINK] Broken Markdown image '{ref}' in {rpath}")

    # Check local Markdown links
    for ref in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", text):
        if ref.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean = unquote(ref.split("?")[0].split("#")[0])
        if not clean:
            continue
        if not (base_dir / clean).resolve().exists():
            report.error(f"[LINK] Broken local link '{ref}' in {rpath}")

    # Check balanced <details> tags
    opens = len(re.findall(r"<details\b", text, re.IGNORECASE))
    closes = len(re.findall(r"</details>", text, re.IGNORECASE))
    if opens != closes:
        report.error(
            f"[HTML] Unbalanced <details> tags in {rpath} (open={opens}, close={closes})"
        )

    # Guard against accidental LLM prose degeneration loops
    if PROSE_LOOP_RE.search(text):
        report.error(f"[QUALITY] Degenerate adverb chain or cleanup marker in {rpath}")

    return referenced


def check_labs(report: AuditReport) -> tuple[int, int, dict[str, tuple[str, str]]]:
    domains = sorted(
        (d for d in LABS_DIR.iterdir() if d.is_dir()), key=lambda p: p.name
    )
    lab_levels: dict[str, tuple[str, str]] = {}

    for dom in domains:
        if not DOMAIN_RE.match(dom.name):
            report.error(f"[NAMING] Invalid domain directory name: labs/{dom.name}")

        labs = sorted((l for l in dom.iterdir() if l.is_dir()), key=lambda p: p.name)
        for lab in labs:
            lab_rel = f"{dom.name}/{lab.name}"
            if not LAB_RE.match(lab.name):
                report.error(f"[NAMING] Invalid lab slug: labs/{lab_rel}")

            pt_path = lab / "README.md"
            en_path = lab / "README-en.md"
            if not pt_path.exists():
                report.error(f"[LAB] Missing README.md in labs/{lab_rel}")
                continue
            if not en_path.exists():
                report.error(f"[LAB] Missing README-en.md in labs/{lab_rel}")
                continue

            pt_text = pt_path.read_text(encoding="utf-8")
            en_text = en_path.read_text(encoding="utf-8")

            # Language switcher & back links
            if "./README-en.md" not in pt_text:
                report.error(f"[PARITY] Missing EN switcher in labs/{lab_rel}/README.md")
            if "./README.md" not in en_text:
                report.error(f"[PARITY] Missing PT switcher in labs/{lab_rel}/README-en.md")
            if "../../../README.md" not in pt_text:
                report.error(f"[NAV] Missing root back-link in labs/{lab_rel}/README.md")
            if "../../../README-en.md" not in en_text:
                report.error(
                    f"[NAV] Missing root back-link in labs/{lab_rel}/README-en.md"
                )

            # Canonical H2 contract
            pt_h2 = [
                h.strip() for h in re.findall(r"^##\s+(.+)$", pt_text, re.MULTILINE)
            ]
            en_h2 = [
                h.strip() for h in re.findall(r"^##\s+(.+)$", en_text, re.MULTILINE)
            ]

            if pt_h2 != CANONICAL_H2_PT:
                report.error(
                    f"[CONTRACT] PT H2 mismatch in labs/{lab_rel}/README.md\n"
                    f"  Expected: {CANONICAL_H2_PT}\n"
                    f"  Actual:   {pt_h2}"
                )
            if en_h2 != CANONICAL_H2_EN:
                report.error(
                    f"[CONTRACT] EN H2 mismatch in labs/{lab_rel}/README-en.md\n"
                    f"  Expected: {CANONICAL_H2_EN}\n"
                    f"  Actual:   {en_h2}"
                )

            # Difficulty badges (strip fenced code blocks so triple backticks don't misalign)
            pt_no_code = re.sub(r"```[\s\S]*?```", "", pt_text)
            en_no_code = re.sub(r"```[\s\S]*?```", "", en_text)
            pt_levels = [
                m for m in re.findall(r"`([^`]+)`", pt_no_code) if m in VALID_LEVELS_PT
            ]
            en_levels = [
                m for m in re.findall(r"`([^`]+)`", en_no_code) if m in VALID_LEVELS_EN
            ]
            if not pt_levels:
                report.error(
                    f"[BADGE] Missing valid PT level badge in labs/{lab_rel}/README.md"
                )
            if not en_levels:
                report.error(
                    f"[BADGE] Missing valid EN level badge in labs/{lab_rel}/README-en.md"
                )
            lab_levels[lab_rel] = (
                pt_levels[0] if pt_levels else "",
                en_levels[0] if en_levels else "",
            )

            # Images, links & orphan assets
            refs_pt = check_markdown_images_and_links(pt_path, pt_text, report)
            refs_en = check_markdown_images_and_links(en_path, en_text, report)
            all_refs = refs_pt | refs_en

            assets_dir = lab / "assets"
            if assets_dir.exists():
                for asset in sorted(assets_dir.iterdir()):
                    if asset.is_file():
                        asset_rel = f"assets/{asset.name}".lower()
                        if asset_rel not in all_refs:
                            report.error(
                                f"[ORPHAN] Unused asset in labs/{lab_rel}/{asset_rel}"
                            )

    return len(domains), len(lab_levels), lab_levels


def check_root_catalog(
    domain_count: int,
    lab_count: int,
    lab_levels: dict[str, tuple[str, str]],
    report: AuditReport,
) -> None:
    link_re = re.compile(r"\(\./labs/([^)]+?)/\)\*\*\s*\|\s*`([^`]+)`")

    for fname, idx in (("README.md", 0), ("README-en.md", 1)):
        path = ROOT / fname
        text = path.read_text(encoding="utf-8")
        check_markdown_images_and_links(path, text, report)

        if f"labs-{lab_count}-" not in text:
            report.error(
                f"[CATALOG] {fname} missing up-to-date labs-{lab_count} badge"
            )
        if f"domains-{domain_count}-" not in text:
            report.error(
                f"[CATALOG] {fname} missing up-to-date domains-{domain_count} badge"
            )

        catalog_map = dict(link_re.findall(text))
        for lab_rel, levels in sorted(lab_levels.items()):
            if lab_rel not in catalog_map:
                report.error(f"[CATALOG] Lab '{lab_rel}' missing from {fname}")
            elif levels[idx] and catalog_map[lab_rel] != levels[idx]:
                report.error(
                    f"[CATALOG] Level mismatch for '{lab_rel}' in {fname}: "
                    f"root='{catalog_map[lab_rel]}' vs lab='{levels[idx]}'"
                )
        for listed in sorted(catalog_map):
            if listed not in lab_levels:
                report.error(f"[CATALOG] Stale lab entry '{listed}' in {fname}")


def main() -> int:
    report = AuditReport()
    check_repo_hygiene(report)
    domain_count, lab_count, lab_levels = check_labs(report)
    check_root_catalog(domain_count, lab_count, lab_levels, report)

    print(
        f"AWS-Labs Governance Audit: {domain_count} domains, {lab_count} labs checked."
    )
    if report.warnings:
        print(f"\nWarnings ({len(report.warnings)}):")
        for w in report.warnings:
            print(f"  WARN: {w}")

    if report.errors:
        print(f"\nErrors ({len(report.errors)}):")
        for err in report.errors:
            print(f"  FAIL: {err}")
        return 1

    print("ALL GOVERNANCE CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
