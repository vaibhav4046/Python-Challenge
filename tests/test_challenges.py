import unittest

import arrays
import numbers as challenge_numbers
import objects
import real_world_application as rwa
import strings


class StringsTest(unittest.TestCase):
    def test_pronoun_i_not_pair(self):
        self.assertEqual(
            strings.capitalize_pronoun_i(strings.sentence),
            'When I went to the mall I bought a pair of shoes.',
        )

    def test_count_a_case_insensitive(self):
        self.assertEqual(strings.count_letter('aAbB', 'a'), 2)
        self.assertEqual(strings.count_letter(strings.py_history, 'a'), 44)

    def test_scream(self):
        self.assertEqual(
            strings.uppercase_word(strings.text, 'scream'),
            'I SCREAM, you SCREAM, we all SCREAM for icecream',
        )


class NumbersTest(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(challenge_numbers.total, 19)

    def test_multiples(self):
        result = challenge_numbers.multiples_between(3, 20, 100)
        self.assertEqual(result[0], 21)
        self.assertEqual(result[-1], 99)
        self.assertEqual(len(result), 27)
        self.assertEqual(challenge_numbers.multiples_between(3, 21, 21), [21])
        self.assertEqual(challenge_numbers.multiples_between(3, 22, 23), [])

    def test_average(self):
        self.assertAlmostEqual(challenge_numbers.average(challenge_numbers.scores), 85.4)
        with self.assertRaises(ValueError):
            challenge_numbers.average([])


class ObjectsTest(unittest.TestCase):
    def test_values_replaced(self):
        self.assertNotEqual(objects.me.get('name'), 'Jake Overall')
        self.assertEqual(list(objects.me), ['name', 'age', 'hair color'])


class ArraysTest(unittest.TestCase):
    def test_contacts(self):
        self.assertEqual(arrays.initial_count, 0)
        self.assertEqual(len(arrays.contacts), 5)

    def test_instructors(self):
        self.assertEqual(
            [p['name'] for p in arrays.instructors],
            ['Mark Ohnsman', 'Darryl Kilzer', 'Tom Day'],
        )


class SlugTest(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(rwa.slugify('Macaroni and Cheese'), 'macaroni-and-cheese')
        self.assertEqual(rwa.slugify("  Robin's  Egg Blue "), 'robin-s-egg-blue')

    def test_all_colors(self):
        self.assertEqual(len(rwa.crayola1990_slugs), len(rwa.crayola1990))
        for slug in rwa.crayola1990_slugs:
            self.assertRegex(slug, r'^[a-z0-9]+(-[a-z0-9]+)*$')


if __name__ == '__main__':
    unittest.main()
