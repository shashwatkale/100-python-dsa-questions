# Arrays & Hashing

## Pattern overview
Arrays and hashing help us store and access data efficiently with indexing and fast lookups. This pattern often appears in problems involving duplicates, frequency counts, grouping, and unique values.

## Problems

- [ ] 01. Two Sum — Easy
- [ ] 02. Contains Duplicate — Easy
- [ ] 03. Valid Anagram — Easy
- [ ] 04. Group Anagrams — Medium
- [ ] 05. Top K Frequent Elements — Medium
- [ ] 06. Product of Array Except Self — Medium
- [ ] 07. Longest Consecutive Sequence — Medium

## Progress

- [ ] 01. Two Sum
- [ ] 02. Contains Duplicate
- [ ] 03. Valid Anagram
- [ ] 04. Group Anagrams
- [ ] 05. Top K Frequent Elements
- [ ] 06. Product of Array Except Self
- [ ] 07. Longest Consecutive Sequence

## How to use this pattern folder

- Problem files are intentionally unsolved. Each file contains only the
	problem statement and a function skeleton. Implementations should be added
	in feature branches and submitted via PRs.

- Quick run (ad-hoc):

```bash
python 01_arrays_hashing/01_two_sum.py
```

- Run all tests for this folder (if tests exist):

```bash
python -m unittest discover 01_arrays_hashing/tests -v
```

- Where to add tests: place unit tests under `01_arrays_hashing/tests/`.
	Test filenames should use the `test_*.py` pattern and import the function from
	the sibling module, for example:

```python
from 01_arrays_hashing.01_two_sum import two_sum

def test_two_sum_example():
		assert two_sum([2,7,11,15], 9) == [0,1]
```

Follow the repository `CONTRIBUTING.md` for PR and commit message rules.
