import unittest

from textutils import slugify


class SlugifyTest(unittest.TestCase):
    def test_lowercases_and_joins_words(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_drops_punctuation(self):
        self.assertEqual(slugify("Ship it, now!"), "ship-it-now")

    def test_folds_accented_letters_to_plain_letters(self):
        self.assertEqual(slugify("Café Déjà Vu"), "cafe-deja-vu")

    def test_folds_capital_and_diaeresis_letters(self):
        self.assertEqual(slugify("Ångström über naïve"), "angstrom-uber-naive")


if __name__ == "__main__":
    unittest.main()
