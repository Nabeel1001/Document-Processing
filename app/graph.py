from typing import TypedDict, List, Dict, Any, Annotated


from langgraph.graph import StateGraph, END

from app.agents.segregator import segregate_pages
from app.agents.id_agent import extract_identity
from app.agents.discharge_agent import extract_discharge
from app.agents.bill_agent import extract_bill
from app.agents.aggregator import aggregate


# ---------------- STATE ---------------- #

class Page(TypedDict):
    page_number: int
    text: str


class ClaimState(TypedDict, total=False):

    # Read-only input
    claim_id: Annotated[str, "keep"]

    pages: List[Page]

    classified: Dict[str, List[Page]]

    id_data: Dict[str, Any]

    discharge_data: Dict[str, Any]

    bill_data: Dict[str, Any]

    result: Dict[str, Any]





# ---------------- NODES ---------------- #

def segregator_node(state: ClaimState):

    pages = state["pages"]

    classified = segregate_pages(pages)

    # Return ONLY updated key
    return {
        "classified": classified
    }


def id_node(state: ClaimState):

    pages = state["classified"].get("identity_document", [])

    id_data = extract_identity(pages)

    return {
        "id_data": id_data
    }


def discharge_node(state: ClaimState):

    pages = state["classified"].get("discharge_summary", [])

    discharge_data = extract_discharge(pages)

    return {
        "discharge_data": discharge_data
    }


def bill_node(state: ClaimState):

    pages = state["classified"].get("itemized_bill", [])

    bill_data = extract_bill(pages)

    return {
        "bill_data": bill_data
    }


def aggregator_node(state: ClaimState):

    final = aggregate(
        state.get("id_data"),
        state.get("discharge_data"),
        state.get("bill_data")
    )

    return {
        "result": {
            "claim_id": state.get("claim_id"),
            "data": final
        }
    }



# ---------------- GRAPH ---------------- #

def build_graph():

    builder = StateGraph(ClaimState)

    # Register nodes
    builder.add_node("segregator", segregator_node)
    builder.add_node("id_agent", id_node)
    builder.add_node("discharge_agent", discharge_node)
    builder.add_node("bill_agent", bill_node)
    builder.add_node("aggregator", aggregator_node)

    # Entry
    builder.set_entry_point("segregator")

    # Parallel execution
    builder.add_edge("segregator", "id_agent")
    builder.add_edge("segregator", "discharge_agent")
    builder.add_edge("segregator", "bill_agent")

    # Join
    builder.add_edge("id_agent", "aggregator")
    builder.add_edge("discharge_agent", "aggregator")
    builder.add_edge("bill_agent", "aggregator")

    # End
    builder.add_edge("aggregator", END)

    return builder.compile()
