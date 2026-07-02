import unittest
from data_processor import (
    bubble_sort,
    find_duplicates,
    calculate_statistics,
    word_frequency,
    top_n_words,
    process_numbers,
    process_text,
)


class TestBubbleSort(unittest.TestCase):
    def test_sorts_integers(self):
        self.assertEqual(bubble_sort([3, 1, 2]), [1, 2, 3])

    def test_already_sorted(self):
        self.assertEqual(bubble_sort([1, 2, 3]), [1, 2, 3])

    def test_reverse_sorted(self):
        self.assertEqual(bubble_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_single_element(self):
        self.assertEqual(bubble_sort([42]), [42])

    def test_empty(self):
        self.assertEqual(bubble_sort([]), [])

    def test_with_duplicate_values(self):
        self.assertEqual(bubble_sort([2, 2, 1]), [1, 2, 2])


class TestFindDuplicates(unittest.TestCase):
    def test_finds_duplicates(self):
        result = find_duplicates([1, 2, 2, 3, 3, 4])
        self.assertIn(2, result)
        self.assertIn(3, result)

    def test_no_duplicates(self):
        self.assertEqual(find_duplicates([1, 2, 3]), [])

    def test_all_same(self):
        self.assertEqual(find_duplicates([7, 7, 7]), [7])


class TestStatistics(unittest.TestCase):
    def test_mean(self):
        stats = calculate_statistics([1, 2, 3, 4, 5])
        self.assertAlmostEqual(stats["mean"], 3.0)

    def test_median_odd_count(self):
        stats = calculate_statistics([1, 3, 5])
        self.assertEqual(stats["median"], 3)

    def test_median_even_count(self):
        stats = calculate_statistics([1, 2, 3, 4])
        self.assertEqual(stats["median"], 2.5)

    def test_mode(self):
        stats = calculate_statistics([1, 2, 2, 3])
        self.assertEqual(stats["mode"], 2)


class TestWordFrequency(unittest.TestCase):
    def test_basic_count(self):
        result = word_frequency("hello world hello")
        self.assertEqual(result["hello"], 2)
        self.assertEqual(result["world"], 1)

    def test_case_insensitive(self):
        result = word_frequency("Hello hello HELLO")
        self.assertEqual(result["hello"], 3)

    def test_punctuation_stripped(self):
        result = word_frequency("hello, world!")
        self.assertIn("hello", result)
        self.assertIn("world", result)

    def test_top_n(self):
        top = top_n_words("a a a b b c", 1)
        self.assertIn("a", top)


class TestPipeline(unittest.TestCase):
    def test_process_numbers_shape(self):
        sorted_data, dupes, stats = process_numbers(50)
        self.assertIsInstance(sorted_data, list)
        self.assertIsInstance(dupes, list)
        self.assertIn("mean", stats)

    def test_process_text_shape(self):
        freq, top5 = process_text(50)
        self.assertIsInstance(freq, dict)
        self.assertIsInstance(top5, list)


if __name__ == "__main__":
    unittest.main()
