Tests for Arrays & Hashing pattern

- Place tests under this folder following the `test_*.py` naming pattern.
- Run tests for this pattern with:

```bash
python -m unittest discover 01_arrays_hashing/tests -v
```

- Tests should import functions from the sibling module, for example:

```python
from 01_arrays_hashing.01_two_sum import two_sum

class TestTwoSum:
    def test_example(self):
        assert two_sum([2,7,11,15], 9) == [0,1]
```

- Do not add solutions to problem files unless you are ready to submit a PR.
- Keep tests deterministic and focused on behavior, not implementation details.
