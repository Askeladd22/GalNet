"""Static checks for GalNet's shared English/Italian text catalogue."""
import re
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGE = 9072813


class Localisation(unittest.TestCase):
    def test_catalogue_and_references(self):
        def read(path, lang):
            root = ET.parse(path).getroot()
            self.assertEqual(root.attrib["id"], lang)
            page = root.find(f"page[@id='{PAGE}']")
            self.assertIsNotNone(page)
            strings = {t.attrib["id"]: t.text for t in page.findall("t")}
            self.assertEqual(len(strings), len(page.findall("t")))
            self.assertTrue(all(strings.values()))
            return strings
        english = read(ROOT / "t" / f"{PAGE}.xml", "44")
        italian = read(ROOT / "t" / f"{PAGE}-L039.xml", "39")
        self.assertEqual(english.keys(), italian.keys())
        for key in english:
            with self.subTest(id=key):
                self.assertEqual(sorted(re.findall(r"%\d+", english[key])),
                                 sorted(re.findall(r"%\d+", italian[key])))
        scripts = (ROOT / "md/galaxy_news_network.xml",
                   ROOT / "optional/GalNetOptions/md/galnet_options.xml")
        refs = set()
        for path in scripts:
            ET.parse(path)
            refs.update(re.findall(r"\{" + str(PAGE) + r",(\d+)\}", path.read_text(encoding="utf-8")))
        self.assertEqual(refs, set(english))


if __name__ == "__main__":
    unittest.main()
