from app import SupportAgent

def main():
    agent = SupportAgent()
    
    # Test cases to demonstrate Agent reasoning
    test_queries = [
        "How do I reset my password?",
        "Urgent: CEO laptop is having VPN issues!",
        "Draft a response for someone with email errors"
    ]

    for i, query in enumerate(test_queries, 1):
        print(f"\nTest {i}: {query}")
        print(f"Response: {agent.run(query)}")

if __name__ == "__main__":
    main()