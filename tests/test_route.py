import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "design-pass" / "scripts"))
import route  # noqa: E402

ROUTING = (ROOT / "skills" / "design-pass" / "references" / "routing.md").read_text()


def make_skills(base, names):
    for n in names:
        d = Path(base) / n
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(f"---\nname: {n}\n---\n")


class ParseTests(unittest.TestCase):
    def test_real_routing_parses(self):
        routes, installs = route.parse_routing(ROUTING)
        self.assertGreaterEqual(len(routes), 10)
        for r in routes:
            self.assertTrue(r["keywords"], r["surface"])
            self.assertTrue(r["primary"], r["surface"])

    def test_every_routed_skill_has_install_row(self):
        routes, installs = route.parse_routing(ROUTING)
        for r in routes:
            for name in r["primary"] + r["secondary"]:
                self.assertIn(name, installs, name)

    def test_install_commands_and_unknown_source(self):
        _, installs = route.parse_routing(ROUTING)
        self.assertEqual(installs["review-animations"], "npx skills add emilkowalski/skills@review-animations")
        self.assertIsNone(installs["dataviz"])

    def test_missing_table_raises(self):
        with self.assertRaises(ValueError):
            route.parse_routing("# nothing here\n")


class RouteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.a = str(Path(self.tmp.name) / "claude")
        self.b = str(Path(self.tmp.name) / "agents")
        Path(self.a).mkdir()
        Path(self.b).mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_marketing_falls_back_to_installed(self):
        make_skills(self.b, ["impeccable"])
        r = route.route("make the landing page look less generic", ROUTING, [self.a, self.b])
        self.assertEqual(r["surface"], "Marketing / landing page")
        self.assertEqual(r["primary"]["name"], "impeccable")
        self.assertEqual(r["primary"]["installed_in"], self.b)
        self.assertEqual(r["secondary"]["name"], "animate")
        self.assertIsNone(r["secondary"]["installed_in"])

    def test_first_in_chain_wins(self):
        make_skills(self.a, ["design-taste-frontend"])
        make_skills(self.b, ["impeccable"])
        r = route.route("hero section looks like ai slop", ROUTING, [self.a, self.b])
        self.assertEqual(r["primary"]["name"], "design-taste-frontend")

    def test_none_installed_gives_install_command(self):
        r = route.route("polish the settings form and modal", ROUTING, [self.a])
        self.assertEqual(r["surface"], "Product UI")
        self.assertIsNone(r["primary"])
        out = route.render(r)
        self.assertIn("none installed", out)
        self.assertIn("npx skills add pbakaus/impeccable@impeccable", out)

    def test_critique_motion(self):
        r = route.route("the lackluster animation feels like animation for the sake of it", ROUTING, [self.a])
        self.assertEqual(r["chain"][0]["name"], "review-animations")

    def test_layout_bug_routes_to_responsive_qa(self):
        r = route.route("the table is cut off on mobile and overflowing", ROUTING, [self.a])
        self.assertEqual(r["chain"][0]["name"], "responsive-qa")
        self.assertIsNone(r["secondary"])

    def test_named_skill_reported(self):
        make_skills(self.a, ["apple-design"])
        r = route.route("apple-design this onboarding sheet", ROUTING, [self.a])
        self.assertEqual([s["name"] for s in r["named"]], ["apple-design"])
        self.assertTrue(r["named"][0]["installed_in"])

    def test_unknown_source_rendered(self):
        r = route.route("the kpi charts look flat", ROUTING, [self.a])
        self.assertIn("dataviz: not installed -> source unknown", route.render(r))

    def test_no_match(self):
        r = route.route("hello there", ROUTING, [self.a])
        self.assertIsNone(r["surface"])
        self.assertIn("no keyword match", route.render(r))

    def test_keyword_needs_word_boundary(self):
        # "raw" must not match inside "drawer"
        r = route.route("drawer", ROUTING, [self.a])
        self.assertIsNone(r["surface"])

    def surface(self, q):
        return route.route(q, ROUTING, [self.a])

    def test_surface_word_beats_taste_word(self):
        r = self.surface("make the dashboard look less generic")
        self.assertEqual(r["surface"], "Product UI")
        self.assertEqual(r["chain"][0]["name"], "impeccable")

    def test_landing_generic_is_marketing(self):
        self.assertEqual(self.surface("the landing page looks generic")["surface"], "Marketing / landing page")

    def test_taste_only_is_marketing(self):
        self.assertEqual(self.surface("looks generic")["surface"], "Marketing / landing page")

    def test_polish_settings_form_is_product_ui(self):
        # routing.md: "polish" is a taste word; settings and form are surface words
        self.assertEqual(self.surface("polish the settings form")["surface"], "Product UI")

    def test_page_transition_is_motion_new(self):
        self.assertEqual(self.surface("add a page transition")["surface"], "Motion: new")

    def test_overflows_is_layout_bug(self):
        self.assertEqual(self.surface("it overflows on mobile")["surface"], "Layout bug, not taste")

    def test_blank_line_inside_table_is_skipped(self):
        md = ("| Surface | Keywords | Primary | Good secondary |\n| --- | --- | --- | --- |\n"
              "| A | alpha | `a` | — |\n\n| B | beta | `b` | — |\n")
        routes, _ = route.parse_routing(md)
        self.assertEqual([r["surface"] for r in routes], ["A", "B"])

    def test_cli_json(self):
        make_skills(self.a, ["emil-design-eng"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = route.main(["--json", "--skills-dir", self.a, "polish", "the", "toast"])
        self.assertEqual(code, 0)
        data = json.loads(buf.getvalue())
        self.assertEqual(data["primary"]["name"], "emil-design-eng")

    def test_cli_bad_routing_path(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = route.main(["--routing", str(Path(self.tmp.name) / "nope.md"), "x"])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
