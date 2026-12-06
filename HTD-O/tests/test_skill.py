"""The HTD skill grill-test-case (../skills/grill-test-case, same repository): its worked example export, a test
description in the HTD-O schema plus a configurations file, passes the JSON Schema, converts to RDF and validates."""
from pathlib import Path

import pytest
from rdflib import Graph, URIRef

from htdo.validate import validate

pytest.importorskip("linkml_runtime")
from htdo.description import Profile, check, load, to_rdf  # noqa: E402

SKILL = Path(__file__).resolve().parents[2] / "skills" / "grill-test-case"
DESCRIPTION = SKILL / "examples" / "LightDimmer.test-description.json"
CONFIGURATIONS = SKILL / "examples" / "LightDimmer.configurations.jsonld"

pytestmark = pytest.mark.skipif(not SKILL.is_dir(), reason="HTD-O used without the repository's skills folder")


def test_skill_description_follows_schema():
    doc = load(DESCRIPTION)
    assert not check(doc)
    assert doc["conforms_to"] == "https://w3id.org/htd-o/schema/test-description/0.2"


def test_skill_description_conforms_without_warnings():
    rep = validate(to_rdf(load(DESCRIPTION)))
    assert rep.conforms and not rep.results, rep.text()


def test_skill_refs_resolve_in_configurations():
    doc, pr = load(DESCRIPTION), Profile()
    for p, ns in doc.get("prefixes", {}).items():
        pr.prefixes[p] = ns if isinstance(ns, str) else ns["namespace"]
    conf = Graph().parse(CONFIGURATIONS, format="json-ld")
    defined = set(conf.subjects())
    refs = [v for lst in pr.lists for node in doc.get(lst, []) for k, vs in node.items() if k.endswith("_ref")
            for v in (vs if isinstance(vs, list) else [vs])]
    assert refs
    external = ("scmd:",)          # SCM-O's domain taxonomy, defined by SCM-O
    missing = [r for r in refs if not r.startswith(external) and URIRef(pr.expand(r)) not in defined]
    assert not missing, missing


def test_skill_links_stay_inside_the_plugin():
    """Only skills/ is copied on plugin install: no relative link in it may point outside that folder."""
    import re
    plugin = SKILL.parent
    for md in plugin.rglob("*.md"):
        for target in re.findall(r"\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            resolved = (md.parent / target.split("#")[0]).resolve()
            assert resolved.is_relative_to(plugin.resolve()), f"{md.relative_to(plugin)}: {target}"
            assert resolved.exists(), f"{md.relative_to(plugin)}: {target}"


def test_configurations_context_matches_the_skill_context_and_levels_agree():
    """The example inlines scm-o.context.jsonld (plus its own prefix); every container states SCM-O's
    configurationLevel matching its HTD system configuration type, so it is valid without SCM-O's HTD interface."""
    import json
    skill_ctx = json.loads((SKILL / "scm-o.context.jsonld").read_text())
    skill_ctx = skill_ctx.get("@context", skill_ctx)
    example = json.loads(CONFIGURATIONS.read_text())
    ex_ctx = example["@context"]
    assert {k: v for k, v in ex_ctx.items() if k in skill_ctx} == skill_ctx
    assert all(isinstance(v, str) and v.startswith(("urn:", "http")) for k, v in ex_ctx.items() if k not in skill_ctx)
    assert skill_ctx["scm"] == "https://w3id.org/scm-o#" and skill_ctx["scmd"] == "https://w3id.org/scm-o/domains#"
    level = {"htd:TC-GSC": "scm:Generic", "htd:TS-SC": "scm:Specific", "htd:E-SC": "scm:Specific"}
    containers = [n for n in example["graph"] if "containerSCType" in n]
    assert containers
    for n in containers:
        assert n.get("configurationLevel") == level[n["containerSCType"]], n["id"]


def _scmo_dir():
    """An SCM-O checkout (heukai/system-configuration-modeling): $SCMO_DIR, or next to this repository."""
    import os
    for d in (os.environ.get("SCMO_DIR"), SKILL.parents[2] / "system-configuration-modeling"):
        if d and (Path(d) / "ontologies/scm-o/contexts/configurations.context.jsonld").exists():
            return Path(d)
    return None


def test_skill_context_is_scmo_configurations_context():
    """The skill's scm-o.context.jsonld is SCM-O's published configurations context, merged with its HTD interface
    context (core first): scmo.contexts.context(htd=True). The skill keeps this local copy so exports parse offline."""
    import json
    scmo = _scmo_dir()
    if scmo is None:
        pytest.skip("no SCM-O checkout (set SCMO_DIR)")
    core = json.loads((scmo / "ontologies/scm-o/contexts/configurations.context.jsonld").read_text())["@context"]
    htd = json.loads((scmo / "ontologies/scm-o/htd-interface/configurations-htd.context.jsonld").read_text())["@context"]
    skill = json.loads((SKILL / "scm-o.context.jsonld").read_text())["@context"]
    assert skill == {**core, **htd}
