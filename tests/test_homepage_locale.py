"""Regression tests for display-only localization; no network/Streamlit runtime needed."""
import ast
import json
import string
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from country_display import display_country, build_country_index, _names

def literal(tree, name):
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == name for t in n.targets))

class HomepageLocaleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = (ROOT/'dashboard_redesigned.py').read_text(encoding='utf-8')
        app = ast.parse(cls.app)
        network = ast.parse((ROOT/'network_language.py').read_text(encoding='utf-8'))
        cls.dictionary = literal(network,'TRANSLATIONS')
        # Reproduce the original merge logic, not an unconditional overwrite.
        for group in ('_VACCINE_CONTENT','_VACCINE_UI','_VACCINE_HOME'):
            for code, terms in literal(app,group).items():
                current=cls.dictionary[code]
                for key,val in terms.items():
                    en=cls.dictionary['en'].get(key,key)
                    if code=='en' or val not in (key,en) or current.get(key,key) in (key,en):
                        current[key]=val
        cls.keys=json.loads((ROOT/'tests/homepage_locale_keys.json').read_text(encoding='utf-8'))
    def translated(self, code, key):
        val=self.dictionary[code].get(key)
        return bool(val) and (code=='en' or val != self.dictionary['en'].get(key,key))
    def test_60_tracked_labels_and_36_code_descriptions(self):
        self.assertEqual(len(self.keys['labels']),60)
        self.assertEqual(len(self.keys['code_keys']),36)
        for lang in ('nan','zh','zh-Hant'):
            for key in self.keys['labels']+self.keys['code_keys']:
                self.assertTrue(self.translated(lang,key), (lang,key))
            key="Disease file '{file}' needs columns {required}. Found: {found}"
            fields={field for _,field,_,_ in string.Formatter().parse(self.dictionary[lang][key]) if field}
            self.assertEqual(fields,{'file','required','found'})
    def test_71_locales_67_core_and_honest_pending_notice(self):
        self.assertEqual(len(self.dictionary),71)
        missing={code for code in self.dictionary if not all(self.translated(code,k) for k in self.keys['core'])}
        self.assertEqual(missing,{'cnh','ctd','nv','rom'})
        for code in set(self.dictionary)-missing:
            self.assertTrue(self.translated(code,'translation in development'))
    def test_localized_country_labels_do_not_reinterpret_geography(self):
        self.assertEqual(len(_names()),61)
        self.assertEqual(display_country('United States','USA','zh-Hant'),'美國 (USA)')
        self.assertEqual(display_country('United States','USA','es'),'Estados Unidos (USA)')
        self.assertEqual(display_country('United States','USA','nan'),'United States')
        self.assertEqual(display_country('World','ZZZ','zh'),'World')
        self.assertEqual(display_country('United States','USA','en'),'United States')
        self.assertEqual(build_country_index([('Congo','COG'),('Congo','COD'),('France','FRA'),('France','FRA')]),{'France':'FRA'})
    def test_source_selections_and_csv_preserved(self):
        self.assertIn('format_func=_country_label, placeholder=_ui_text("All locations")', self.app)
        self.assertIn('filtered[filtered["name"].isin(chosen_countries)]',self.app)
        self.assertIn('locations=country_cases["code"]',self.app)
        self.assertIn('filtered.to_csv(index=False)',self.app)
        self.assertIn('display = df.copy()',self.app)
        self.assertIn('_network_language.translate("🌍 Global Vaccination & Disease Dashboard")',self.app)

if __name__=='__main__':
    unittest.main()
