"""Static checks for GalNet's shared English/Italian text catalogue."""
import re
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGE = 9072813


class Localisation(unittest.TestCase):
    def test_native_catalogue_filenames(self):
        self.assertEqual({p.name for p in (ROOT / "t").glob("*.xml")},
                         {"0001-l044.xml", "0001-l039.xml"})

    def test_ticker_colour_spans(self):
        ticker_ids = {36, 39, 40, 41, 45, 49, 50, 59, 63, 64, 65}
        for path in (ROOT / "t").glob("*.xml"):
            for entry in ET.parse(path).findall(".//t"):
                key = int(entry.attrib["id"])
                value = entry.text or ""
                with self.subTest(file=path.name, id=key):
                    if key in ticker_ids:
                        self.assertRegex(value, r"^\\033#[0-9A-F]{8}#[^\\:]+:\\033X ")
                        self.assertEqual(value.count(r"\033"), 2)
                        self.assertNotIn(r"\n", value)
                    else:
                        self.assertNotIn(r"\033", value)

    def test_catalogue_and_references(self):
        def read(path, lang):
            root = ET.parse(path).getroot()
            self.assertEqual(root.attrib["id"], lang)
            page = root.find(f"page[@id='{PAGE}']")
            self.assertIsNotNone(page)
            strings = {t.attrib["id"]: t.text for t in page.findall("t")}
            self.assertEqual(len(strings), len(page.findall("t")))
            self.assertTrue(all(strings.values()))
            for key, value in strings.items():
                with self.subTest(id=key, language=lang):
                    self.assertNotRegex(value, r"[\r\n]")  # TextDB requires escaped line breaks.
            return strings
        english = read(ROOT / "t" / "0001-l044.xml", "44")
        italian = read(ROOT / "t" / "0001-l039.xml", "39")
        self.assertEqual(english.keys(), italian.keys())
        for key in english:
            with self.subTest(id=key):
                self.assertEqual(sorted(re.findall(r"%\d+", english[key])),
                                 sorted(re.findall(r"%\d+", italian[key])))
                self.assertEqual(english[key].count(r"\n"), italian[key].count(r"\n"))
        scripts = (ROOT / "md/galaxy_news_network.xml",
                   ROOT / "optional/GalNetOptions/md/galnet_options.xml")
        refs = set()
        for path in scripts:
            ET.parse(path)
            refs.update(re.findall(r"\{" + str(PAGE) + r",(\d+)\}", path.read_text(encoding="utf-8")))
        self.assertEqual(refs, set(english))


if __name__ == "__main__":
    unittest.main()
