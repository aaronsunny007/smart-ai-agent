from agents.agent import run_agent

def main():
    print("\n==============================")
    print("🤖 AI Agent Ready")
    print("Type 'exit' to quit")
    print("==============================\n")

    while True:
        try:
            query = input("You: ").strip()

            if not query:
                print("⚠️ Please enter a question.\n")
                continue

            if query.lower() in ["exit", "quit"]:
                print("\n👋 Exiting agent. Goodbye!\n")
                break

            print("\n🔄 Thinking...\n")

            response = run_agent(query)

            print(response)
            print("\n------------------------------\n")

        except KeyboardInterrupt:
            print("\n\n👋 Interrupted. Exiting.\n")
            break

        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()