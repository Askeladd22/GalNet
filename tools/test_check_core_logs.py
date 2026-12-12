import unittest
from check_core_logs import audit_logs

READY = '[Ready] Core=125 Age=0 Objects=100 Sectors=12\n'
SCAN = '[MarketScan] Age=600 Stations=4 Yards=2 Buys=8 Sells=6\n'
BULLETIN = '[Bulletin] Age=600 Published=5\n'
CORE = READY + (SCAN + BULLETIN) * 2
DEBUG = '[Init   ] 0.00 Entering startmenu\n'


class LogChecks(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(audit_logs(CORE, DEBUG, '125'), ([], 2, 2))

    def test_invalid(self):
        cases = {
            'empty debug': (CORE, ''),
            'wrong version': (CORE.replace('Core=125', 'Core=124'), DEBUG),
            'mixed versions': (CORE + READY.replace('125', '124'), DEBUG),
            'empty watch group': (CORE.replace('Objects=100', 'Objects=0'), DEBUG),
            'empty sector group': (CORE.replace('Sectors=12', 'Sectors=0'), DEBUG),
            'one window': (READY + SCAN + BULLETIN, DEBUG),
            'too many articles': (CORE.replace('Published=5', 'Published=6'), DEBUG),
            'malformed bulletin': (CORE.replace('Published=5', 'Published=?'), DEBUG),
            'missing scan': (CORE.replace(SCAN, '', 1), DEBUG),
            'wrong order': (READY + BULLETIN + SCAN + SCAN + BULLETIN, DEBUG),
            'zero samples': (CORE.replace('Stations=4 Yards=2 Buys=8 Sells=6', 'Stations=0 Yards=0 Buys=0 Sells=0'), DEBUG),
            'too many stations': (CORE.replace('Stations=4', 'Stations=25'), DEBUG),
            'too many candidates': (CORE.replace('Buys=8', 'Buys=9'), DEBUG),
            'yard count exceeds stations': (CORE.replace('Yards=2', 'Yards=5'), DEBUG),
            'malformed scan': (CORE.replace('Buys=8', 'Buys=?'), DEBUG),
            'core engine error': (CORE, DEBUG + '[=ERROR=] 1.00 Script failed\nContext: md.GalNet_Core.Core\n'),
            'companion engine error': (CORE, DEBUG + '[=ERROR=] 1.00 GalNetOptions invalid\n'),
        }
        for name, (core, debug) in cases.items():
            with self.subTest(name=name):
                self.assertTrue(audit_logs(core, debug, '125')[0])

    def test_unrelated_error_not_attributed(self):
        debug = DEBUG + '[=ERROR=] 1.00 Other mod failed\n[Scripts] 1.01 GalNet_Core ready\n'
        self.assertEqual(audit_logs(CORE, debug, '125')[0], [])


if __name__ == '__main__':
    unittest.main()
