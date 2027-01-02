class AIAgent:
    def __init__(self, name, model_name, instructions):
        self.name = name
        self.model_name = model_name
        self.instructions = instructions
        self.memory = []

    def show_info(self):
        print(f"Agent Name: {self.name}")
        print(f"Model: {self.model_name}")
        print(f"Instructions: {self.instructions}")
        print(f"Memory: {self.memory}")

    def add_memory(self, data):
        self.memory.append(data)
        print(f"Added to memory: {data}")

    def show_memory(self):
        print(f"Agent Memory: {self.memory}")

    def run(self, task):
        print(f"\n[{self.name}] Thinking...")
        print(f"Instructions: {self.instructions}")
        print(f"Previous memory: {self.memory}")
        print(f"Performing task: {task}")
        self.add_memory(task)


class ResearchAgent(AIAgent):
    def __init__(self, name, model_name, instructions):
        super().__init__(name, model_name, instructions)

    def research(self, topic):
        print(f"\n[{self.name}] Searching information about: {topic}...")
        self.run(f"Research on {topic}")

    def summarize(self, text):
        print(f"\n[{self.name}] Summarizing...")
        summary = f"Summary of '{text}'"
        print(summary)
        return summary


class CodingAgent(AIAgent):
    def __init__(self, name, model_name, instructions):
        super().__init__(name, model_name, instructions)

    def explain_code(self, code):
        print(f"\n[{self.name}] Explaining code:\n{code}")
        self.run("Explain code snippet")

    def review_code(self, code):
        print(f"\n[{self.name}] Reviewing code:\n{code}")
        self.run("Review code snippet")


# --- Testing (Assignment Test Data) ---
agent1 = ResearchAgent("Research Bot", "GPT", "Research topics")
agent2 = CodingAgent("Coding Bot", "Claude", "Help with Python")

# Step 1 Output
print("--- Agent 1 Info ---")
agent1.show_info()

print("\n--- Agent 2 Info ---")
agent2.show_info()

# Extra Testing for Child Class Methods
agent1.research("Python OOP")
agent1.summarize("OOP stands for Object-Oriented Programming.")
agent1.show_memory()

agent2.explain_code("print('Hello, AI Agent!')")
agent2.review_code("def add(a, b): return a + b")
agent2.show_memory()
