import os
import json
from google import genai
from google.genai import types


# 1. Initialize the Gemini Client
# It will automatically pick up the GEMINI_API_KEY environment variable.
# Or you can pass it directly: client = genai.Client(api_key="YOUR_KEY")
client = genai.Client()
MODEL_NAME = "gemini-3.1-flash-lite"

# Function 1: Ask Gemini to generate a clean structured outline
def generate_outline(topic: str) -> list:
    prompt = f"""
    Create a 3-bullet point outline for a blog post about '{topic}'. 
    Return ONLY a JSON list of strings representing the bullet points. 
    Example format: ["Intro", "Benefits", "Conclusion"]
    """
    
    # We enforce JSON output so our code can easily loop through the results
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        )
    )
    
    # Parse the JSON string from Gemini back into a Python list
    return json.loads(response.text)


# Function 2: Ask Gemini to write a section based on one outline point
def write_section(topic: str, bullet_point: str) -> str:
    prompt = f"Write a detailed, engaging blog paragraph for the section: '{bullet_point}' within a broader post about '{topic}'."
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text


# Function 3: Combine everything into Markdown format
def combine_and_format(topic: str, paragraphs: list) -> str:
    blog_post = f"# Blog Post: {topic}\n\n"
    for paragraph in paragraphs:
        blog_post += paragraph + "\n\n"
    return blog_post


# Agent Workflow Controller
def run_blog_agent(topic: str):
    print(f"🤖 Agent started. Goal: Write a blog about '{topic}'...")
    
    # Step 1: Agent plans the outline via Gemini
    print("📋 Generating outline...")
    outline = generate_outline(topic)
    print(f"Outline created: {outline}")

    # Step 2: Agent drafts paragraphs section by section
    paragraphs = []
    for bullet in outline:
        print(f"✍️ Writing section: {bullet}...")
        paragraph = write_section(topic, bullet)
        paragraphs.append(paragraph)

    # Step 3: Agent compiles the final deliverable
    print("🚀 Finalizing formatting...")
    final_post = combine_and_format(topic, paragraphs)
    
    return final_post


# Run the Agent
if __name__ == "__main__":
    topic = "LLM"
    completed_blog = run_blog_agent(topic)
    
    print("\n--- FINAL OUTPUT ---")
    print(completed_blog)