# 100+ Python DSA — Practice & Curriculum

A pattern-based collection of Python data-structures-and-algorithms (DSA) problems
designed for interview preparation and incremental learning.

**Repository goals:** concise lessons, original implementations, and reproducible
tests so learners can build skills from first principles.

**Quick Links**
- Contribution guide: [CONTRIBUTING.md](CONTRIBUTING.md)
- Agent & workspace rules: [AGENTS.md](AGENTS.md)
- License: [LICENSE](LICENSE)

**Repository layout**
- Top-level numbered folders contain problem sets grouped by pattern (for example,
  `01_arrays_hashing/`).
- Each problem file is a standalone Python script and may include a short header
  with the lesson reference and complexity notes.

How to run a solution

Windows / macOS / Linux (with Python 3.x installed):

```bash
python path/to/problem_file.py
```

Running tests (where a `tests/` folder exists):

```bash
python -m unittest discover -v
```

Per-PR validation (local checks used by maintainers):

```bash
# run repository audits used by CI
python3 scripts/audit_lessons.py
python3 scripts/audit_certifications.py

# For a lesson folder:
cd phases/NN-phase/MM-lesson/code
python3 main.py && python3 -m unittest discover tests -v
```

Contribution guidelines

- Follow the one-lesson-per-commit rule and the commit message format described
  in `CONTRIBUTING.md`.
- Add clear learning objectives to `docs/en.md` and include at least five unit
  tests for runnable lesson code.
- New lessons must include documentation, code, quiz.json, and tests as described
  in `AGENTS.md`.

Support & contact

If you want help opening a PR, creating a lesson, or syncing with CI, open an
issue or ask in the repository Discussions.

Thank you for contributing — happy learning!

