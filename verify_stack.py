import requests, json

print("=== 5.1: host bridge to Ollama ===")
print(requests.get("http://host.docker.internal:11434/api/tags").json())

print("=== step 4: Python chat call ===")
response = requests.post(
    "http://host.docker.internal:11434/api/chat",
    json={
        "model": "llama3.2",
        "messages": [{"role": "user", "content": "What is 2 + 2?"}],
        "stream": False,
    },
)
print(json.dumps(response.json(), indent=2))