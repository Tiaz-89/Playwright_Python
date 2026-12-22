import pytest

@pytest.mark.smoke
def test_login():
    print("This is login test")

@pytest.mark.regression
def test_registration():
    print("This is registration test")

@pytest.mark.smoke
@pytest.mark.regression
def test_search():
    print("This is search test")