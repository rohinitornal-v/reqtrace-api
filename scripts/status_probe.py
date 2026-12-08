import requests

CODES = {
    200: "Ok",
    201: "Created",
    204: "No Content",
    401: "Login first",
    403: "Not Allowed",
    404: "Not Found",
    409: "Already Exists",
    422: "Invalid Content",
    500: "Server Broke",
}
CLASSES = {2: "Success", 4: "Client Error", 5: "Server Error"}

for code, meaning in CODES.items():
    r = requests.get(f"https://httpbin.org/status/{code}", timeout=10)
    print(r.status_code, CLASSES[r.status_code // 100], meaning)
