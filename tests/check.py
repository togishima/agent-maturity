"""Static package and fixture checks. No model calls."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skill = root / "skills/agent-maturity/SKILL.md"
source = skill.read_text(encoding="utf8")
assert source.startswith("---\nname: agent-maturity\ndescription: ")
assert 0 < len(source.splitlines()[2][13:]) <= 1024
assert source.splitlines()[3] == "---"
assert re.findall(r"^\|([1-7]) ", source, re.M) == list("1234567")
assert (root / "LICENSE").read_text().startswith("MIT License")
blocks = []
for filename in ("README.md", "README.ja.md"):
    doc = (root / filename).read_text(encoding="utf8")
    blocks.append(re.findall(r"```sh\n(.*?)\n```", doc, re.S))
    for link in re.findall(r"\]\(([^)]+)\)", doc):
        assert link.startswith("https://") or (root / link).is_file()
assert len(blocks[0]) == 3 and blocks[0] == blocks[1]
ids = set()
for line in (root / "tests/cases.psv").read_text().splitlines()[1:]:
    key, record, expected = line.split("|")
    assert key and key not in ids and record.strip()
    assert re.fullmatch(r"[?1-7] / (provisional )?[?1-7]( each)?", expected)
    ids.add(key)
assert {"missing", "duplicate", "mixed", "solo", "rollback", "memory",
        "split", "alert", "report", "dialogue", "cycles"} <= ids
print(f"Static checks passed for package and {len(ids)} fixture rows")
