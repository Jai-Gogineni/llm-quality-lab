import pytest
from src.optimizers.token_optimizer import count_tokens, estimate_cost

def test_count_tokens():
    assert count_tokens('Hello world') == 2

def test_estimate_cost():
    assert estimate_cost(1000) > 0
