import requests
import json

def test_tasks():
    base_url = "http://localhost:8000/api"
    
    # 1. Login to get token (using the user from previous signup test)
    print("Logging in...")
    login_payload = {
        "email": "test_user_v8@example.com",
        "password": "password123"
    }
    login_resp = requests.post(f"{base_url}/auth/login", json=login_payload)
    if login_resp.status_code != 200:
        print(f"Login failed: {login_resp.text}")
        return
    
    token = login_resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("Login successful.")

    # 2. Create a task
    print("\nCreating a task...")
    task_payload = {
        "title": "Test Task from Script",
        "description": "This is a test task to verify schema fixes"
    }
    create_resp = requests.post(f"{base_url}/tasks", json=task_payload, headers=headers)
    print(f"Create Task Status: {create_resp.status_code}")
    print(f"Create Task Response: {json.dumps(create_resp.json(), indent=2)}")

    # 3. List tasks
    print("\nListing tasks...")
    list_resp = requests.get(f"{base_url}/tasks", headers=headers)
    print(f"List Tasks Status: {list_resp.status_code}")
    if list_resp.status_code == 200:
        tasks = list_resp.json()
        print(f"Found {len(tasks)} tasks.")
        for task in tasks:
            print(f"- {task['title']} (ID: {task['id']}, Completed: {task['completed']})")
    else:
        print(f"List tasks failed: {list_resp.text}")

if __name__ == "__main__":
    test_tasks()
