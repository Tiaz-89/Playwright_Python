import time, pytest
from playwright.sync_api import expect
from jsonschema import validate, ValidationError

def test_get_post(api_request):
 
    response = api_request.get("https://jsonplaceholder.typicode.com/posts/1",
                               headers = {
                                            "Accept": "application/json",
                                            "Authorization": "Bearer test_token_123"
                                        })

    assert response.status == 200
    data = response.json()

    assert data["id"] == 1

    print("API validation successful")


def test_create_post(api_request):

    response = api_request.post("https://jsonplaceholder.typicode.com/posts/",
                                data={"title": "Playwright API Testing", "body": "Learning POST requests", "userId": 1})

    assert response.status == 201
    data = response.json()

    assert data["title"] == "Playwright API Testing"
    assert data["userId"] == 1
    assert data["id"] is not None

    print("Post created successfully")         

def test_update_post(api_request):

    response = api_request.put("https://jsonplaceholder.typicode.com/posts/1",
                                data={
                                        "id": 1,
                                        "title": "Updated Playwright Title",
                                        "body": "Updated Playwright API content",
                                        "userId": 1
                                        })

    assert response.status == 200
    data = response.json()

    assert data["title"] == "Updated Playwright Title"
    assert data["userId"] == 1
    assert data["id"] == 1
    assert data["body"] == "Updated Playwright API content"

    print("Post updated successfully")   

def test_patch_post(api_request):

    response = api_request.patch("https://jsonplaceholder.typicode.com/posts/1",
                                data={ "title": "PATCH Updated Title"})

    assert response.status == 200
    data = response.json()

    assert data["title"] == "PATCH Updated Title"
    assert data["id"] == 1

    print("Post partially updated successfully")

def test_delete_post(api_request):

    response = api_request.delete("https://jsonplaceholder.typicode.com/posts/1")  

    assert response.status == 200
    print("Post deleted successfully")  

def test_get_post_params(api_request):
 
    response = api_request.get("https://jsonplaceholder.typicode.com/posts", params={"userId":1})

    assert response.status == 200
    data = response.json()

    assert len(data) > 1

    for i in range(len(data)):
        assert data[i]["userId"] == 1

def test_response_header(api_request):

    start_time = time.time()
    response = api_request.get("https://jsonplaceholder.typicode.com/posts/1")

    end_time = time.time()
    response_time = end_time - start_time

    assert response.status == 200

    
    assert response_time < 2 
    print(response_time)

    # assert  "application/json" in response.headers["content-type"]

def test_validate_api_response(api_request):

    response = api_request.post("https://jsonplaceholder.typicode.com/posts",data = {"title":"","body":"","userId":1})

    print(response.status)

    # assert response.status == 200

    # data = response.json()

    # assert "title" in data

    # assert "id" in data

    # assert isinstance(data["id"],int)
    # assert isinstance(data["title"],str)

    # assert data["userId"] == 1

    # assert data["body"] is not None




def test_validate_schema(api_request):
    response = api_request.get("https://jsonplaceholder.typicode.com/users/1")

    assert response.status == 200

    schema = {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "name": {"type": "string"},
                    "username": {"type": "string"},
                    "email": {"type": "string"},
                    "additionalProperties": False
                },
                "required": ["id", "name", "username", "email"]
            }

    validate(instance=response.json(), schema=schema)

def test_validate_nested_schema(api_request):
    response = api_request.get("https://jsonplaceholder.typicode.com/users/1")
    
    assert response.status == 200

    schema = {"type":"object",
              "properties":{
                  "id":{"type":"integer"},
                  "name":{"type":"string"},
                  "address":{"type":"object",
                            "properties":{
                                "street":{"type": "string"},
                                "city":{"type": "string"},
                                "zipcode":{"type":"string"}
                            },
                            "required":["street","city","zipcode"]}
                            },
                    "required":["id","name","address"]
              }

    validate(instance=response.json(), schema=schema)

def test_validate_array_schema(api_request):
    response = api_request.get("https://jsonplaceholder.typicode.com/posts")
    
    assert response.status == 200

    schema = {"type":"array",
              "minItems":5,
              "maxItems":150,
              "items":{
                  "type":"object",
                  "properties":{
                      "id":{"type":"integer"},
                      "userId":{"type":"integer"},
                      "title":{"type":"string"},
                      "body":{"type":"string"}
                  },
                  "required":["id","userId","title","body"]
              }
              }

    validate(instance=response.json(), schema=schema)

def test_validate_string():
    data = {
    "username": "John",
    "status": "active"
    }

    schema = {
        "type":"object",
        "properties":{
            "username":{
                "type":"string",
                "minLength":3,
                "maxLength":10,
                "pattern":"^[A-Za-z]+$"
                },
            "status":{
                "type":"string",
                "enum":["active","inactive","pending"]
            }
        },
        "required":["username","status"]

        }


    validate(instance=data, schema=schema)

def test_invalid_validation():
    data = {
    "age": "25"
    }

    schema = {"type":"object",
              "properties":{
                  "age":{"type":"integer"}
              },
              "required":["age"]
              }

    # try:
    #     validate(instance=data, schema=schema)

    # except ValidationError as e:
    #     print("Schema validation failed")
    #     print(e.message)
    #     raise

    with pytest.raises(ValidationError) as exc_info:
        validate(instance=data, schema=schema)

    print("Schema validation failed")
    print(exc_info.value.message)


def test_api_ui(api_request,page):
    response = api_request.get("https://jsonplaceholder.typicode.com/users/1")

    assert response.status == 200

    data = response.json()
    assert data["name"] == "Leanne Graham"

    page.goto("https://the-internet.herokuapp.com/login")
    expect(page.get_by_text("Login page")).to_be_visible()

def test_post_set_tear(api_request, create_post):
    get_response = api_request.get(f"https://jsonplaceholder.typicode.com/posts/{create_post}")

    assert get_response.status == 200


def test_api_login(api_request):
    response = api_request.post("https://dummyjson.com/auth/login",
                                data={
                                    "username":"emilys",
                                    "password":"emilyspass"

    })

    assert response.status == 200

    data = response.json()
    
    token = data["accessToken"]
    
    protected_api_response = api_request.get("https://dummyjson.com/auth/me",
                                headers = {"Authorization" : f"Bearer {token}"})
    
    assert protected_api_response.status == 200

    api_data = protected_api_response.json()
    assert api_data["username"] == "emilys"

def test_mock_user_api(page):

    def mock_response(route):
        route.fulfill(
            status = 200, 
            content_type="application/json",
              body ={
                    "id": 2,
                    "name": "Alice",
                    "role": "QA Engineer"
                })
    
    page.route("**/api/users/2", mock_response)
    page.goto("https://the-internet.herokuapp.com/")


    
