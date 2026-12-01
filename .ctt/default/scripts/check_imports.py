"""Check that all imports work as expected in the built package."""

from pprint import pprint

import test_template

pprint(vars(test_template))  # ruff:ignore[p-print]
