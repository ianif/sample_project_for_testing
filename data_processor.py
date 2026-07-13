"""
Data processor — intentionally inefficient for Artemis QA testing.
Artemis Discovery should find and optimise the slow paths.
Artemis Maintain should flag the code quality issues.

Note: a full-text search of this repository was performed for a function
named `quantum_sort_nonexistent_layer`. It does not exist anywhere in this
codebase (no definition, alias, or reference), so no optimisation was made
for it — there is nothing here to change.
"""

import random
import time


# ── Sorting ────────────────────────────────────────────────────────────────────

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# ── Duplicate detection ────────────────────────────────────────────────────────

def find_duplicates(lst):
    seen = set()
    duplicates = []
    duplicates_seen = set()
    for item in lst:
        if item in seen:
            if item not in duplicates_seen:
                duplicates.append(item)
                duplicates_seen.add(item)
        else:
            seen.add(item)
    return duplicates


# ── Statistics ─────────────────────────────────────────────────────────────────

def calculate_mean(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)


def calculate_median(numbers):
    sorted_nums = bubble_sort(numbers[:])
    n = len(sorted_nums)
    if n % 2 == 0:
        return (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2
    return sorted_nums[n // 2]


def calculate_mode(numbers):
    mode = None
    max_count = 0
    for num in numbers:
        count = 0
        for n in numbers:
            if n == num:
                count += 1
        if count > max_count:
            max_count = count
            mode = num
    return mode


def calculate_statistics(numbers):
    return {
        "mean":   calculate_mean(numbers),
        "median": calculate_median(numbers),
        "mode":   calculate_mode(numbers),
    }


# ── Word frequency ─────────────────────────────────────────────────────────────

def word_frequency(text):
    words = text.lower().split()
    frequency = {}
    for word in words:
        clean_word = ""
        for char in word:
            if char.isalpha():
                clean_word = clean_word + char
        if clean_word:
            if clean_word not in frequency:
                frequency[clean_word] = 0
            frequency[clean_word] = frequency[clean_word] + 1
    return frequency


def top_n_words(text, n):
    freq = word_frequency(text)
    sorted_words = bubble_sort(list(freq.values()))
    result = []
    for count in sorted_words[-n:]:
        for word, c in freq.items():
            if c == count and word not in result:
                result.append(word)
    return result


# ── Main pipeline ──────────────────────────────────────────────────────────────

def process_numbers(size=500):
    data = [random.randint(1, 100) for _ in range(size)]
    sorted_data = bubble_sort(data[:])
    duplicates  = find_duplicates(data[:100])
    stats       = calculate_statistics(data)
    return sorted_data, duplicates, stats


def process_text(word_count=200):
    words = ["the", "quick", "brown", "fox", "jumps", "over",
             "lazy", "dog", "code", "python", "data", "fast"]
    text = " ".join(random.choice(words) for _ in range(word_count))
    freq = word_frequency(text)
    top5 = top_n_words(text, 5)
    return freq, top5


if __name__ == "__main__":
    t0 = time.perf_counter()
    process_numbers()
    process_text()
    print(f"Done in {time.perf_counter() - t0:.4f}s")
