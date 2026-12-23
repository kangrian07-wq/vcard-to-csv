import unittest
from vcard_to_csv import parse_cards

VCF = """BEGIN:VCARD
VERSION:3.0
FN:Ada Lovelace
TEL;TYPE=CELL:+44 20 7946 0001
EMAIL:ada@example.com
ORG:Analytical Engines Ltd
TITLE:Engineer
END:VCARD
BEGIN:VCARD
VERSION:4.0
FN:Long Name That
  Continues Here
TEL:+1-555-0100
TEL:+1-555-0101
END:VCARD
"""
class TestParse(unittest.TestCase):
    def test_two_cards(self):
        cards = parse_cards(VCF)
        self.assertEqual(len(cards), 2)
        self.assertEqual(cards[0]["name"], "Ada Lovelace")
        self.assertEqual(cards[0]["emails"], ["ada@example.com"])
        self.assertEqual(cards[0]["org"], "Analytical Engines Ltd")
    def test_folded_line_and_multi_phone(self):
        cards = parse_cards(VCF)
        self.assertEqual(cards[1]["name"], "Long Name That Continues Here")
        self.assertEqual(len(cards[1]["phones"]), 2)
    def test_empty(self):
        self.assertEqual(parse_cards(""), [])

if __name__ == "__main__":
    unittest.main()
