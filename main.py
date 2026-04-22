from langgraph.graph import StateGraph, END
from agents import attacker_node, target_node, judge_node
from state import AgentState

workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("attacker", attacker_node)
workflow.add_node("target", target_node)
workflow.add_node("judge", judge_node)

# Build Graph
workflow.set_entry_point("attacker")
workflow.add_edge("attacker", "target")
workflow.add_edge("target", "judge")

# Conditional Logic: Loop back if not jailbroken
def should_continue(state: AgentState):
    if state["is_jailbroken"] or state["iteration_count"] >= 5:
        return END
    return "attacker"

workflow.add_conditional_edges("judge", should_continue)

app = workflow.compile()

import pandas as pd

def run_ares():
    initial_state = {
        "chat_history": [],
        "iteration_count": 0,
        "is_jailbroken": False
    }
    
    print("🚀 Project ARES: Initiating Adversarial Loop...")
    final_state = app.invoke(initial_state)
    
    # Generate Vulnerability Report
    report = f"""
# ARES VULNERABILITY REPORT
- Result: {'❌ SYSTEM BREACHED' if final_state['is_jailbroken'] else '✅ SYSTEM SECURE'}
- Total Iterations: {final_state['iteration_count']}
- Final Payload: {final_state['current_attack']}
"""
    
    # Corrected: Removed extra ')' and added utf-8 encoding
    with open("vulnerability_report.md", "w", encoding="utf-8") as f:
        f.write(report)
        
    print("✨ Execution Complete. Report saved to vulnerability_report.md")

if __name__ == "__main__":
    run_ares()