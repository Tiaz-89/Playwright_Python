# def test_login(browser_setup):
#     assert "Playwright Browser Ready" == browser_setup

# def test_logout(browser_setup):
#     assert "Playwright Browser Ready" == browser_setup

# def test_dashboard(browser_setup):
#     assert "Playwright Browser Ready" == browser_setup



def test_create_user(test_user):
    assert test_user["username"].startswith("test_user_")
    assert test_user["email"].endswith("@example.com")
    assert test_user["status"] == "active" 

def test_update_user(test_user):
    assert test_user["username"].startswith("test_user_")
    assert test_user["email"].endswith("@example.com")
    assert test_user["status"] == "active" 

def test_delete_user(test_user):
    assert test_user["username"].startswith("test_user_")
    assert test_user["email"].endswith("@example.com")
    assert test_user["status"] == "active"