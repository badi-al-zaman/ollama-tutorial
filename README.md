# Ollama Tutorial

This project demonstrates basic usage of Ollama and LlamaIndex in Python for working with language models and text data.

## Structure

- **Basics/**  
  Contains scripts for interacting with Ollama models.
  - `main.py`: Example script for running a model.
  - `pure_request.py`: Script for making direct requests to the model.
  - `Modelfile`: Configuration or model definition file.

- **llama-index/**  
  Shows how to use LlamaIndex for text data processing.
  - `starter.py`: Loads and queries text data using LlamaIndex.
  - `data/paul_graham_essay.txt`: Sample text file used for indexing and querying.

## Getting Started

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run example scripts:
   ```
   python Basics/main.py
   python llama-index/starter.py
   ```

## Purpose

- Learn how to interact with Ollama models.
- Index and query text data using LlamaIndex.

---
Feel free to explore the scripts for more details!