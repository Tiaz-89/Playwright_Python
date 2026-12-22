import pytest

# @pytest.mark.smoke
# def test_login():
#     print("test_login")

# @pytest.mark.regression
# def test_registration():
#     print("test_registration")

# @pytest.mark.smoke
# @pytest.mark.regression
# def test_search():
#     print("test_search")

@pytest.mark.skip(reason="Login feature under maintenance")
def test_login():
    print("test_login")

@pytest.mark.xfail(reason="known payment bug")
def test_payment():
    assert 2 == 3

@pytest.mark.xfail(strict=True)
def test_search():
    assert 2 == 2