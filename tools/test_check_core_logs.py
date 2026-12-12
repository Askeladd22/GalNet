import unittest
from check_core_logs import audit_logs

READY = '[Ready] Core=132 Age=0 Objects=100 Sectors=12\n'
SCAN = '[MarketScan] Age=600 Stations=4 Yards=2 Buys=8 Sells=6\n'
PROBE = '[MarketProbe] Age=600 Offers=20 StockReadable=15 BadOffer=1 MissingStock=2 InvalidStock=2\n'
SUMMARY = '[CombatSummary] Age=600 Military=5 Trade=2 Mining=1 Other=1 Stations=1 Sectors=3 SectorTotal=10 FactionTotal=10\n'
BULLETIN = '[Bulletin] Age=600 Ships=9 Stations=1 Published=5\n'
CORE = READY + (SCAN + PROBE + SUMMARY + BULLETIN) * 2
DEBUG = '[Init   ] 0.00 Entering startmenu\n'


class LogChecks(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(audit_logs(CORE, DEBUG, '132'), ([], 2, 2))

    def test_invalid(self):
        cases = {
            'empty debug': (CORE, ''),
            'wrong version': (CORE.replace('Core=132', 'Core=131'), DEBUG),
            'mixed versions': (CORE + READY.replace('132', '131'), DEBUG),
            'empty watch group': (CORE.replace('Objects=100', 'Objects=0'), DEBUG),
            'empty sector group': (CORE.replace('Sectors=12', 'Sectors=0'), DEBUG),
            'one window': (READY + SCAN + PROBE + BULLETIN, DEBUG),
            'too many articles': (CORE.replace('Published=5', 'Published=6'), DEBUG),
            'malformed bulletin': (CORE.replace('Published=5', 'Published=?'), DEBUG),
            'missing scan': (CORE.replace(SCAN, '', 1), DEBUG),
            'wrong order': (READY + BULLETIN + SCAN + PROBE + SCAN + PROBE + BULLETIN, DEBUG),
            'zero samples': (CORE.replace('Stations=4 Yards=2 Buys=8 Sells=6', 'Stations=0 Yards=0 Buys=0 Sells=0'), DEBUG),
            'too many stations': (CORE.replace('Stations=4', 'Stations=25'), DEBUG),
            'too many candidates': (CORE.replace('Buys=8', 'Buys=9'), DEBUG),
            'yard count exceeds stations': (CORE.replace('Yards=2', 'Yards=5'), DEBUG),
            'malformed scan': (CORE.replace('Buys=8', 'Buys=?'), DEBUG),
            'missing combat summary': (CORE.replace(SUMMARY, '', 1), DEBUG),
            'incorrect ship breakdown': (CORE.replace('Military=5', 'Military=6'), DEBUG),
            'incorrect sector sum': (CORE.replace('SectorTotal=10', 'SectorTotal=9'), DEBUG),
            'incorrect faction sum': (CORE.replace('FactionTotal=10', 'FactionTotal=11'), DEBUG),
            'invalid sector count': (CORE.replace('Sectors=3', 'Sectors=0'), DEBUG),
            'missing probe': (CORE.replace(PROBE, '', 1), DEBUG),
            'unaccounted offer': (CORE.replace('Offers=20', 'Offers=21'), DEBUG),
            'missing stock count': (CORE.replace('MissingStock=2', 'MissingStock=?'), DEBUG),
            'no readable stock': (CORE.replace('StockReadable=15 BadOffer=1', 'StockReadable=0 BadOffer=16'), DEBUG),
            'no offers': (CORE.replace(PROBE, '[MarketProbe] Age=600 Offers=0 StockReadable=0 BadOffer=0 MissingStock=0 InvalidStock=0\n'), DEBUG),
            'core engine error': (CORE, DEBUG + '[=ERROR=] 1.00 Script failed\nContext: md.GalNet_Core.Core\n'),
            'text database newline': (CORE, DEBUG + '[=ERROR=] 0.00 [XLib::TextDB::ConvertTextDBString] Found newline in text: 9072813-38\n'),
            'text lookup failed': (CORE, DEBUG + '[=ERROR=] 0.00 Property lookup failed: readtext.{9072813L}.{19L}\n'),
            'companion engine error': (CORE, DEBUG + '[=ERROR=] 1.00 GalNetOptions invalid\n'),
        }
        for name, (core, debug) in cases.items():
            with self.subTest(name=name):
                self.assertTrue(audit_logs(core, debug, '132')[0])

    def test_unrelated_error_not_attributed(self):
        debug = DEBUG + '[=ERROR=] 1.00 Other mod failed\n[Scripts] 1.01 GalNet_Core ready\n'
        self.assertEqual(audit_logs(CORE, debug, '132')[0], [])


if __name__ == '__main__':
    unittest.main()
