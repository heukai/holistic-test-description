"""The HTD skill grill-test-case (../skills/grill-test-case, same repository): its example export validates."""
from pathlib import Path

import pytest
from rdflib import Graph

from htdo.validate import parse, validate

SKILL = Path(__file__).resolve().parents[2] / "skills" / "grill-test-case"
EXPORT = SKILL / "examples" / "LightDimmer.test-case.jsonld"

pytestmark = pytest.mark.skipif(not SKILL.is_dir(), reason="HTD-O used without the repository's skills folder")


def test_skill_example_parses_offline():
    g = Graph().parse(EXPORT, format="json-ld")
    assert len(g) > 0


def test_skill_example_conforms_without_warnings():
    rep = validate(parse([EXPORT]))
    assert rep.conforms and not rep.results, rep.text()
