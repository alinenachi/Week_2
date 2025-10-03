from api_client import get_user, get_todos_for_user, get_posts_broken_endpoint

def summarize_user(user_id: int):
    print(f"[app] Summarizing user_id={user_id}")
    user = get_user(user_id)

    full_name = user["fullName"]
    print("[app] User full name:", full_name)

    todos = get_todos_for_user(user_id)
    total = len(todos)
    completed = [t for t in todos if t.get("completed") is True]

    ratio = len(todos) / len(completed)

    print(f"[app] Todos total={total} completed={len(completed)} ratio={ratio:.2f}")

def main():
    try:
        summarize_user(1)
        posts = get_posts_broken_endpoint(1)
        print("[app] Fetched posts:", len(posts))
    except Exception as e:
        print("[app] Something went wrong!", e)

if __name__ == "__main__":
    main()