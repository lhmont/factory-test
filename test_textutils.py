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

    def test_max_length_keeps_whole_words_that_fit(self):
        self.assertEqual(slugify("Hello big world", max_length=9), "hello-big")

    def test_max_length_drops_a_word_that_would_be_split(self):
        self.assertEqual(slugify("Hello big world", max_length=8), "hello")

    def test_max_length_cuts_a_first_word_longer_than_the_limit(self):
        self.assertEqual(slugify("Supercalifragilistic", max_length=5), "super")

    def test_no_max_length_keeps_the_whole_slug(self):
        self.assertEqual(slugify("Hello world"), "hello-world")


if __name__ == "__main__":
    unittest.main()
