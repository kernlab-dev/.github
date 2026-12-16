from kernlab_app import greet


def test_greet() -> None:
    assert greet("kernlab") == "hello, kernlab"
