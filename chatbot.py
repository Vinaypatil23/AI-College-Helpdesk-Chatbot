import json

# Load responses
with open("responses.json", "r") as file:
    responses = json.load(file)

print("College Helpdesk Chatbot")
print("Type 'exit' to quit\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Thank you!")
        break

    found = False

    for key in responses:
        if key in user_input:
            print("Bot:", responses[key])
            found = True
            break

    if not found:
        print("Bot: Sorry, I don't understand your question.")