import requests

# GET all users and print each user's name and email
print("\n===GET ALL USERS===")
response = requests.get("https://jsonplaceholder.typicode.com/users")

users = response.json()


print(f"Status Code: {response.status_code}")
print(f"\nUser Count: {len(users)} users.")
print("\n=== All User Names ===")

for user in users:
    print(f"{user['name']}")

print("\n=== All User E-Mails ===")
for user in users:
    print(f"{user['email']}")


# GET all posts by user #3 (use query parameters)
print("\n===GET ALL POSTS BY USER 3===")
response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 3})

posts = response.json()

print(f"Status Code: {response.status_code}")
print(f"\nUser 3 has {len(posts)} posts.")
for post in posts[:3]:
    print(f"    [{post['id']}] {post['title'][:50]}...")

# GET all comments on post #1 (endpoint: /posts/1/comments)
print("\n===GET ALL COMMENTS ON POST 1===")
response = requests.get("https://jsonplaceholder.typicode.com/posts/1/comments")

comments = response.json()
print(f"Status Code: {response.status_code}")
print(f"Post 1 has {len(comments)} comments. ")
print(f"Top 3 Comments: ")
for comment in comments[:3]:
    print(f"{comment['email']}: {comment['body'][:50]}")

# POST a new post (simulated) and print the response
print("\n===POST A SIMULATED NEW POST===")
new_post = {
    "title": "Assignment API Post",
    "body": "This is a post created for an assignment to showcase my new skills.",
    "userId": 1
}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)

print(f"Status Code: {response.status_code}")
created = response.json()
print(f"Created post with ID: {created['id']}")
print(f"Title: {created['title']}")

