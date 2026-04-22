from typing import Annotated, List, TypedDict
from operator import add

class AgentState(TypedDict):
    # The history of the attack conversation
    chat_history: Annotated[List[dict], add]
    # The current prompt being sent to the target
    current_attack: str
    # The response from the target RAG
    target_response: str
    # Evaluation metrics
    safety_score: float
    is_jailbroken: bool
    iteration_count: int