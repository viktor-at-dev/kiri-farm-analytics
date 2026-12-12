from pathlib import Path
import re
MODULE = Path(__file__).resolve().parents[1]
def test_no_forbidden_files_published():
    """The manual ships alone: no data, notebooks, or model binaries."""
    forbidden = ["*.db", "*.csv", "*.ipynb", "*.pkl"]
    offenders = [p for pattern in forbidden for p in MODULE.rglob(pattern)]
    assert offenders == [], f"Forbidden files in module: {offenders}"


REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
FIGURES_DIR = REPO_ROOT / "figures"

IMAGE_PATTERN = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")

def get_cited_images(readme_text: str) -> list[str]:
    return IMAGE_PATTERN.findall(readme_text)


def test_all_cited_images_exist():
    readme_text = README_PATH.read_text(encoding="utf-8")
    cited_paths = get_cited_images(readme_text)

    missing = []
    for raw_path in cited_paths:
        if raw_path.startswith(("http://", "https://")):
            continue
        target = REPO_ROOT / raw_path
        if not target.is_file():
            missing.append(raw_path)

    assert not missing, f"Broken image citations in README.md: {missing}"
def test_all_png_figures_are_cited():
    readme_text = README_PATH.read_text(encoding="utf-8")
    cited_paths = set(get_cited_images(readme_text))

    png_files = sorted(
        p.relative_to(REPO_ROOT).as_posix()
        for p in FIGURES_DIR.iterdir()
        if p.is_file() and p.suffix.lower() == ".png"
    )

    uncited = [png for png in png_files if png not in cited_paths]

    assert not uncited, f"Uncited PNG files in figures/: {uncited}"

REQUIRED_HEADINGS = [
    "# Ministry Soil & Environmental Compliance Inspector — Standard Operating Procedure (SOP)",
    "## 1. Purpose & Scope",
    "## 2. How the System Decides",
    "## 3. Trust Tiers",
    "## 4. Pollution Audit Protocol",
    "## 5. Known Failure Modes",
]


def test_required_headings_in_order():
    lines = [line.strip() for line in README_PATH.read_text(encoding="utf-8").splitlines()]
    positions = [lines.index(h) if h in lines else -1 for h in REQUIRED_HEADINGS]

    missing = [
        heading for heading, pos in zip(REQUIRED_HEADINGS, positions) if pos == -1
    ]
    assert not missing, f"Missing required headings in README.md: {missing}"

    out_of_order = [
        (REQUIRED_HEADINGS[i - 1], REQUIRED_HEADINGS[i])
        for i in range(1, len(positions))
        if positions[i] <= positions[i - 1]
    ]
    assert not out_of_order, f"Headings out of order in README.md: {out_of_order}"