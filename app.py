print("SmartInvest - RAG Based Financial Advisor")

def query_system(question):
    return "This is a sample response based on financial documents."

while True:
    q = input("Ask a financial question (type exit to quit): ")
    if q.lower() == "exit":
        break
    print(query_system(q))
