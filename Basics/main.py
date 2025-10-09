"""_summary_
A simple example of using the Ollama Python client to interact with a local Ollama model.
"""

from ollama import Client

# https://github.com/ollama/ollama-python


# Initialize the Ollama client
client = Client()

# Define the model and the input prompt
MODEL = "llama3.1:8b"  # Replace with your model name
prompt = "What is Python?"

# Send the query to the model
stream_response = client.generate(model=MODEL, prompt=prompt, stream=True)

# Print the response from the model
print("Response from Ollama:")

# print(response.response)
for chunk in stream_response:
    print(chunk.response, end="", flush=True)
    # print(chunk["message"]["content"], end="", flush=True) # using chat method
