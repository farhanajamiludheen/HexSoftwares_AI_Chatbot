from transformers import pipeline

print("Loading AI model... please wait")
chatbot = pipeline("text-generation", model="facebook/opt-125m")

print("Chatbot ready! Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    response = chatbot(user_input, max_new_tokens=50, do_sample=True)
    print(f"Bot: {response[0]['generated_text']}\n")