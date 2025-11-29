import google.generativeai as genai
from config import API_KEY

genai.configure(api_key=API_KEY)

def ask_ai(question):
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(question)
    return response.text

def main():
    print("\n🚀 AI Business Knowledge Agent\n")
    print("Ask any business question. Type 'exit' to stop.\n")

    while True:
        user = input("🧑‍💼 You: ")
        if user.lower() == "exit":
            print("👋 Goodbye!")
            break

        answer = ask_ai(user)
        print("\n🤖 AI Business Advisor:\n", answer, "\n")

if __name__ == "__main__":
    main()
