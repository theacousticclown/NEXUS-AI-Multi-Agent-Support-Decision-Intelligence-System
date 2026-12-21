"""LangGraph workflow for NEXUS-AI support triage.

Each specialist is a real model-backed graph node. Configure OPENAI_API_KEY on the
backend host to enable live inference; no key is read by or sent to the browser.
"""
from typing import TypedDict, List, Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.graph import StateGraph, START, END


class SupportState(TypedDict, total=False):
    message: str
    conversation_id: str
    category: str
    priority: str
    research: str
    analysis: str
    response: str
    requires_human_review: bool
    confidence: float
    trace: List[Dict[str, str]]


def _ask(llm, system_prompt: str, message: str) -> str:
    result = llm.invoke([SystemMessage(content=system_prompt), HumanMessage(content=message)])
    return str(result.content).strip()


def build_support_graph():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, timeout=45, max_retries=2)

    def supervisor(state: SupportState) -> SupportState:
        result = _ask(
            llm,
            "You are the NEXUS support supervisor. Classify the customer issue. "
            "Return exactly three lines: CATEGORY: one short category; PRIORITY: Low, Medium, or High; "
            "ESCALATE: yes or no. Escalate billing disputes, security/privacy incidents, legal threats, "
            "account takeover, safety risks, or requests requiring an irreversible account action.",
            state["message"],
        )
        values = {}
        for line in result.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                values[key.strip().upper()] = value.strip()
        category = values.get("CATEGORY", "General support")[:80]
        priority = values.get("PRIORITY", "Medium").title()
        if priority not in {"Low", "Medium", "High"}:
            priority = "Medium"
        escalate = values.get("ESCALATE", "no").lower().startswith("y")
        return {**state, "category": category, "priority": priority,
                "requires_human_review": escalate,
                "trace": state.get("trace", []) + [{"agent": "Supervisor", "status": "completed",
                "detail": f"{category} · {priority} priority"}]}

    def research(state: SupportState) -> SupportState:
        result = _ask(
            llm,
            "You are the NEXUS research specialist. Identify what information is known from the "
            "customer's message, what is missing, and what policy or account evidence would be needed. "
            "Do not invent company policies, account facts, refunds, or actions. State clearly when "
            "no knowledge-base documents or account records were supplied.",
            state["message"],
        )
        return {**state, "research": result,
                "trace": state.get("trace", []) + [{"agent": "Research", "status": "completed",
                "detail": "Evidence and missing information reviewed"}]}

    def analysis(state: SupportState) -> SupportState:
        result = _ask(
            llm,
            "You are the NEXUS analysis specialist. Assess the issue using only the customer message "
            "and research notes. Give a concise root-cause hypothesis, safe next steps, and confidence "
            "from 0 to 100. Do not claim to have performed account actions. If evidence is insufficient, "
            "say so. End with CONFIDENCE: <number>.",
            "Customer message:\n" + state["message"] + "\nResearch notes:\n" + state["research"],
        )
        confidence = 55.0
        for line in result.splitlines():
            if line.upper().startswith("CONFIDENCE:"):
                try:
                    confidence = max(0.0, min(100.0, float(line.split(":", 1)[1].strip().replace("%", ""))))
                except ValueError:
                    pass
        escalate = state.get("requires_human_review", False) or confidence < 65
        return {**state, "analysis": result, "confidence": confidence,
                "requires_human_review": escalate,
                "trace": state.get("trace", []) + [{"agent": "Analysis", "status": "completed",
                "detail": f"Assessment complete · {confidence:.0f}% confidence"}]}

    def response(state: SupportState) -> SupportState:
        result = _ask(
            llm,
            "You are the NEXUS customer response specialist. Write a helpful, empathetic customer-facing "
            "reply. Never invent policy, promise refunds, claim account access, or say an action was taken. "
            "If evidence is missing, ask for the minimum needed details. If human review is required, "
            "explain that the case is being referred to a support specialist. Keep it concise.",
            "Customer message:\n" + state["message"] + "\nResearch:\n" + state["research"] +
            "\nAnalysis:\n" + state["analysis"] +
            "\nHuman review required: " + str(state.get("requires_human_review", False)),
        )
        return {**state, "response": result,
                "trace": state.get("trace", []) + [{"agent": "Response", "status": "completed",
                "detail": "Customer reply drafted"}]}

    def escalation(state: SupportState) -> SupportState:
        return {**state, "trace": state.get("trace", []) + [{"agent": "Escalation", "status": "review_required",
                "detail": "Human specialist review recommended"}]}

    graph = StateGraph(SupportState)
    graph.add_node("supervisor", supervisor)
    graph.add_node("research", research)
    graph.add_node("analysis", analysis)
    graph.add_node("response", response)
    graph.add_node("escalation", escalation)
    graph.add_edge(START, "supervisor")
    graph.add_edge("supervisor", "research")
    graph.add_edge("research", "analysis")
    graph.add_edge("analysis", "response")
    graph.add_conditional_edges("response", lambda state: "escalation" if state.get("requires_human_review") else END,
                                {"escalation": "escalation", END: END})
    graph.add_edge("escalation", END)
    return graph.compile()
