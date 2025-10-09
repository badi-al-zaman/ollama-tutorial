"""_summary_
A simple example of using the Ollama Python client to interact with a local Ollama model.
"""

from ollama import Client

# https://github.com/ollama/ollama-python


def ollama_chat(prompt="What is Python?", model="llama3.1:8b"):
    """_summary_
    Args:
        prompt (str, optional): _description_. Defaults to "What is Python?".
        model (str, optional): _description_. Defaults to "llama3.1:8b".
    """
    # pass the model and the input prompt

    # Initialize the Ollama client
    client = Client()

    # Send the query to the model
    stream_response = client.generate(model=model, prompt=prompt, stream=True)

    # Print the response from the model
    print("Response from Ollama:")

    # print(response.response)
    for chunk in stream_response:
        print(chunk.response, end="", flush=True)
        # print(chunk["message"]["content"], end="", flush=True) # using chat method


if __name__ == "__main__":
    ollama_chat()
