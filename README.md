# 100+ Python DSA — Practice, Questions & Curriculum

This repository collects 100+ Python problems organised by common interview
patterns. Each problem is intended as a short, self-contained lesson you can
use to practice algorithmic thinking, write a clear solution, and test it
locally.

Goals
- Teach pattern recognition: group problems by the algorithmic idea that
  appears most often in interviews.
- Encourage learning from first principles: include problem statements,
  starter templates, and test cases so you can work through brute-force and
  optimal solutions.
- Provide reproducible exercises: each runnable lesson should include unit
  tests and example inputs/outputs.

Included problems

This repo is organised into numbered folders such as `01_arrays_hashing/`.
Each folder contains multiple problem files. Example patterns include:

| # | Pattern | Problems |
|---|---|---:|
| 1 | Arrays & Hashing | 7 |
| 2 | Two Pointers | 5 |
| 3 | Sliding Window | 6 |
| 4 | Stack | 6 |
| 5 | Binary Search | 5 |
| 6 | Linked List | 4 |
| 7 | Trees | 7 |
| 8 | Heap / Priority Queue | 5 |
| 9 | Backtracking | 4 |
| 10 | Tries | 4 |
| 11 | Graphs | 4 |
| 12 | Dynamic Programming - 1D | 5 |
| 13 | Dynamic Programming - 2D | 4 |

Problem file format
- Filename: short, kebab-case or snake_case describing the task (for example
  `01_two_sum.py`).
- Header (first 4–6 lines): one-line title, short hook, time/space complexity
  notes, and references (if any).
- Each file should include:
  - Problem statement and constraints.
  - One or more function implementations with clear names.
  - Example I/O (docstring or printed sample) and a `if __name__ == "__main__"`
    block for ad-hoc runs.

Example problem header

```python
# Two Sum — simple hash-map
"""
Given an array of integers and a target, return indices of the two numbers
that add up to the target.

Constraints: assume exactly one solution and no reuse of the same element.
Time: O(n), Space: O(n)
"""

def two_sum(nums, target):
    ...
```

How to run solutions and tests

Run a single script:

```bash
python path/to/problem_file.py
```

Run all unit tests (if present):

```bash
python -m unittest discover -v
```

Repository conventions and contribution guide

- One-lesson-per-commit: each new lesson or problem should be an atomic
  commit. Use conventional commit subjects: `feat(phase-NN/MM): <slug>`.
- Documentation: add `docs/en.md` for lesson explanations and `quiz.json` for
  assessment questions when a lesson ships.
- Tests: include at least five deterministic unit tests for runnable lessons.
- Dependencies: keep the project stdlib-first. Allowed Python deps are in
  `AGENTS.md` and `CONTRIBUTING.md`.

Pull request checklist

- [ ] Add or update lesson files in the correct `phases/` or top-level folder.
- [ ] Include an updated `docs/en.md` with learning objectives and example
      usage.
- [ ] Add unit tests and confirm `python -m unittest discover -v` passes.
- [ ] Follow the one-commit-per-lesson rule and use the proper commit message.

Questions, examples and details

Include the following in every problem where appropriate:
- Difficulty: `Easy | Medium | Hard`.
- Example inputs and outputs.
- Edge cases to consider and why certain approaches fail.
- Complexity analysis (time and space) for each implementation.

Maintainers and support

If you need help creating a lesson or opening a PR, raise an issue or use the
repository Discussions. See `CONTRIBUTING.md` for full process and `AGENTS.md`
for workspace rules.

License

This repository is licensed under the terms in `LICENSE`.

Thank you for contributing — happy learning!


