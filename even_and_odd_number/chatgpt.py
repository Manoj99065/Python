import openai

# Set your OpenAI API key
openai.api_key = 'YOUR_API_KEY'

def chat_with_gpt3(prompt):
    # Use the OpenAI API to generate a response
    response = openai.Completion.create(
        engine="text-davinci-003",  # You can use other engines as well
        prompt=prompt,
        temperature=0.7,  # Adjust the temperature for more creative or conservative responses
        max_tokens=150  # Set the maximum number of tokens in the response
    )

    # Extract and return the generated response
    return response.choices[0].text.strip()

# Example conversation
conversation = """
User: Hello, how are you?
ChatGPT: I'm doing well, thank you. How can I assist you today?
User: What's the weather like tomorrow?
ChatGPT: I'm sorry, but I don't have real-time information. You can check a weather website for the most accurate forecast.
"""

# Iterate through the conversation and interact with the chatbot
for message in conversation.split("\n"):
    if message.strip() != "":
        # Append the user's message to the prompt and get the response
        prompt = conversation + f"\nUser: {message.strip()}\nChatGPT:"
        response = chat_with_gpt3(prompt)
        # Print the chatbot's response
        print(response)
