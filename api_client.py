import requests

DEFAULT_TIMEOUT = 0.5
BASE_URL = "https://jsonplaceholder.typicode.com"
BROKEN_BASE_URL = "https://jsonplacehoder.typicode.com"

def get_user(user_id: int):
    url = f"{BASE_URL}/users/{user_id}"
    print(f"[api_client] GET {url} (timeout={DEFAULT_TIMEOUT})")
    resp = requests.get(url, timeout=DEFAULT_TIMEOUT)
    print(f"[api_client] -> status {resp.status_code}")
    return resp.json()

def get_todos_for_user(user_id: int):
    url = f"{BASE_URL}/todos"
    params = {"userid": user_id}
    print(f"[api_client] GET {url} params={params} (timeout={DEFAULT_TIMEOUT})")
    resp = requests.get(url, params=params, timeout=DEFAULT_TIMEOUT)
    print(f"[api_client] -> status {resp.status_code}")
    return resp.json()

def get_posts_broken_endpoint(user_id: int):
    url = f"{BROKEN_BASE_URL}/posts"
    params = {"userId": user_id}
    print(f"[api_client] GET {url} params={params} (timeout={DEFAULT_TIMEOUT})")
    resp = requests.get(url, params=params, timeout=DEFAULT_TIMEOUT)
    print(f"[api_client] -> status {resp.status_code}")
    return resp.json()