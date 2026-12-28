"""AssertTrace demo. The pull request removes student orders without editing this test."""
import pytest


def orders(customer):
    return {"regular": [100], "student": [100]}.get(customer, [])


@pytest.mark.parametrize("customer", ["regular", "student"])
def test_total(customer):
    for total in orders(customer):
        assert total == 100
