"""Small helpers used by the test cases."""

import pytest


def tc_ids(*ids: str):
    """Attach one or more test-plan IDs to a pytest test.

    Example: @tc_ids("TC_HOME_001", "TC_HOME_002")
    """
    return pytest.mark.tc_ids(*ids)
