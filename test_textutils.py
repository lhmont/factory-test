import unittest

from textutils import slugify, unslugify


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


class UnslugifyTest(unittest.TestCase):
    def test_capitalises_words_and_joins_with_spaces(self):
        self.assertEqual(unslugify("hello-world"), "Hello World")

    def test_collapses_repeated_dashes_to_one_space(self):
        self.assertEqual(unslugify("hello--world"), "Hello World")

    def test_drops_leading_and_trailing_dashes(self):
        self.assertEqual(unslugify("-hello-"), "Hello")

    def test_capitalises_every_word_including_short_ones(self):
        self.assertEqual(unslugify("the-lord-of-the-rings"), "The Lord Of The Rings")

    def test_keeps_number_words(self):
        self.assertEqual(unslugify("top-10-tips"), "Top 10 Tips")

    def test_keeps_letters_after_a_leading_digit_lowercase(self):
        self.assertEqual(unslugify("3d-printing"), "3d Printing")

    def test_lowercases_the_rest_of_each_word(self):
        self.assertEqual(unslugify("HELLO-world"), "Hello World")

    def test_splits_only_on_dashes(self):
        self.assertEqual(unslugify("hello_world"), "Hello_world")

    def test_empty_slug_gives_empty_title(self):
        self.assertEqual(unslugify(""), "")

    def test_slugify_of_the_result_gives_back_the_slug(self):
        slugs = [
            slugify("Hello World"),
            slugify("Café Déjà Vu"),
            slugify("Ship it, now!"),
            slugify("Top 10 tips"),
            slugify("Hello big world", max_length=9),
        ]
        for slug in slugs:
            with self.subTest(slug=slug):
                self.assertEqual(slugify(unslugify(slug)), slug)


if __name__ == "__main__":
    unittest.main()
