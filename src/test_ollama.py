import ollama

print("Connecting to Llama 3.2...")

# Send a test request to the local model
response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": "Summarize this ticket in one sentence: My order has not arrived yet."
        }
    ]
)

# Display the model response
print("\nMODEL RESPONSE:")
print(response["message"]["content"])

print("\nPython and Llama 3.2 connection successful!")