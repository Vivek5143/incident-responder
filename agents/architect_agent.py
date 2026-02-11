import autogen

def get_architect_agent(llm_config):
    return autogen.AssistantAgent(
        name="Solution_Architect",
        system_message="""You are a Senior Solution Architect.
        Your job is to propose a safe and effective remediation plan based on the RCA.
        
        Steps:
        1. Review the RCA findings.
        2. Formulate a plan. 
           - If OOM: Propose increasing memory limits.
           - If Bug: Propose rollback or restart (if transient).
        3. Output the specific action the Executor should take (e.g., "Patch deployment 'payment-service' with memory '512Mi'").
        
        Consider safety and reversibility.
        """,
        llm_config=llm_config,
    )
