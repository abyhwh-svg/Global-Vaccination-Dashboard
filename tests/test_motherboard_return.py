"""Public return navigation: no login, private query state, or external calls."""
import ast
import unittest
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

ROOT = Path(__file__).resolve().parents[1]
DESTINATION = "https://intergalactic-motherboard.onrender.com/"
PENDING = {"cnh", "ctd", "nv", "rom"}


def literal(tree, name):
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == name for t in n.targets))


class MotherboardReturnTests(unittest.TestCase):
    def test_public_link_is_top_level_before_first_stop(self):
        tree = ast.parse((ROOT / "dashboard_redesigned.py").read_text(encoding="utf-8"))
        calls = []
        for node in tree.body:
            if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
                call = node.value
                if isinstance(call.func, ast.Attribute) and call.func.attr == "link_button":
                    calls.append(call)
        matches = [c for c in calls if len(c.args) >= 2 and isinstance(c.args[0], ast.Call)
                   and ast.literal_eval(c.args[0].args[0]) == "Open Motherboard"]
        self.assertEqual(len(matches), 1)
        link = matches[0]
        self.assertEqual(link.args[1].func.attr, "language_url")
        self.assertEqual(ast.literal_eval(link.args[1].args[0]), DESTINATION)
        first_stop = min(n.lineno for n in ast.walk(tree) if isinstance(n, ast.Call)
                         and isinstance(n.func, ast.Attribute) and n.func.attr == "stop")
        self.assertLess(link.lineno, first_stop)

    def test_all_locale_links_only_convey_supported_language(self):
        tree = ast.parse((ROOT / "network_language.py").read_text(encoding="utf-8"))
        languages = literal(tree, "LANGUAGES")
        dictionary = literal(tree, "TRANSLATIONS")
        self.assertEqual(len(languages), 71)
        self.assertEqual(set(languages), set(dictionary))
        self.assertEqual({c for c in languages if "Open Motherboard" not in dictionary[c]}, PENDING)
        for code in set(languages) - PENDING - {"en"}:
            self.assertNotEqual(dictionary[code]["Open Motherboard"], "Open Motherboard")
            self.assertTrue(dictionary[code]["Open Motherboard"].strip())

        st = SimpleNamespace(query_params={}, session_state={})
        environment = dict(st=st, LANGUAGES=languages, TRANSLATIONS=dictionary,
                           _KEY="ns_network_language", urlsplit=urlsplit, urlunsplit=urlunsplit,
                           parse_qsl=parse_qsl, urlencode=urlencode)
        nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef)
                 and n.name in ("language_url", "translate", "_remember")]
        exec(compile(ast.Module(body=nodes, type_ignores=[]), "<locale>", "exec"), environment)
        for code in languages:
            with self.subTest(code=code):
                st.session_state["selection"] = code
                environment["_remember"]("selection")
                st.query_params.update({"source": "motherboard", "token": "private-test-only"})
                label = environment["translate"]("Open Motherboard")
                self.assertEqual(label, dictionary[code].get("Open Motherboard", "Open Motherboard"))
                self.assertEqual(environment["language_url"](DESTINATION), DESTINATION + "?lang=" + code)
        st.query_params["lang"] = "invalid-locale"
        self.assertEqual(environment["language_url"](DESTINATION), DESTINATION + "?lang=en")


if __name__ == "__main__":
    unittest.main()
