from langgraph.graph import StateGraph, START, END
from typing import TypedDict

# Student details
student = {
    "name": "Arun",
    "technical_score": 85,
    "communication_score": 75,
    "aptitude_score": 80
}

class StudentState(TypedDict):
    name: str
    technical_score: int
    communication_score: int
    aptitude_score: int
    average: float
    result: str

def calculate_ave(state: StudentState):

    average = (
        state["technical_score"] +
        state["communication_score"] +
        state["aptitude_score"]
    ) / 3

    return {"average": average}

def evaluate_performance(state: StudentState):

    if state["average"] >= 80:
        result = "Placement Ready"

    elif state["average"] >= 60:
        result = "Needs Training"

    else:
        result = "Not Eligible Yet"

    return {"result": result}

graph = StateGraph(StudentState)

graph.add_node("calculate", calculate_ave)
graph.add_node("evaluate", evaluate_performance)

graph.add_edge(START, "calculate")
graph.add_edge("calculate", "evaluate")
graph.add_edge("evaluate", END)

app = graph.compile()

result = app.invoke({
    "name": student["name"],
    "technical_score": student["technical_score"],
    "communication_score": student["communication_score"],
    "aptitude_score": student["aptitude_score"],
    "average": 0,
    "result": ""
})

print("Student Name:", result["name"])
print("Technical Score:", result["technical_score"])
print("Communication Score:", result["communication_score"])
print("Aptitude Score:", result["aptitude_score"])
print("Average:", result["average"])
print("Placement Status:", result["result"])
