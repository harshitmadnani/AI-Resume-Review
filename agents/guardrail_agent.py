from langsmith import traceable

@traceable(name="Guardrail Agent")
def guardrail_agent(state):

    print("\n====================")
    print("GUARDRAIL AGENT HIT")
    print("====================")

    return state