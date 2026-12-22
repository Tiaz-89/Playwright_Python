def get_api_response(api_request,endpoint):
    response = api_request.get(endpoint)
    return response

def post_api_response(api_request,endpoint,data):
    response = api_request.post(endpoint, data = data)
    return response
