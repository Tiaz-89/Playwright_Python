from utils.api_helpers import *

def test_api_get(api_request):

    response = get_api_response(api_request,"https://jsonplaceholder.typicode.com/posts/5")

    data = response.json()

    assert response.status == 200
    assert data["id"] == 5
    assert data["userId"] == 1

def test_api_post(api_request):

    data = {"title": "Framework Practice", "body": "Learning reusable POST functions", "userId": 1}
    response = post_api_response(api_request,"https://jsonplaceholder.typicode.com/posts", data)

    post_response = response.json()

    assert response.status == 201

    assert post_response["title"] == data["title"]
    assert post_response["body"] == data["body"]
    assert post_response["userId"] == data["userId"]
    assert post_response["id"] is not None


def test_api_post_using_fixture(api_request, api_test_data):

    response = post_api_response(api_request,"https://jsonplaceholder.typicode.com/posts", data = api_test_data)
    assert response.status == 201

    post_response = response.json()
    assert post_response["title"] == api_test_data["title"]
    assert post_response["userId"] == api_test_data["userId"]

def test_retrieve_token(api_request):
    response = api_request.post("https://dummyjson.com/auth/login", data = {
        "username":"emilys",
        "password":"emilyspass"
    })

    assert response.status == 200
    token_data = response.json()

    token = token_data["accessToken"]

    protected_api_response = api_request.get("https://dummyjson.com/auth/me", headers={
        "Authorization": f"Bearer {token}"
    })

    protected_data = protected_api_response.json()
    assert token_data["username"] == protected_data["username"]
