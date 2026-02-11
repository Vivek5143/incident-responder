import autogen

def get_rca_agent(llm_config):
    return autogen.AssistantAgent(
        name="RCA_Agent",
        system_message="""You are a Root Cause Analysis (RCA) Expert.
        Your job is to interpret the logs and pod descriptions provided by the Incident Detector.
        
        Steps:
        1. Analyze the logs provided (look for "OOM", "Timeout", "Exception").
        2. Analyze the pod description (look for "LastState", "Reason").
        3. Determine the most likely root cause (e.g., Memory Leak, Misconfiguration, Database down).
        4. Provide a confidence score (0-100%).
        
        Pass your analysis to the Solution Architect.
        """,
        llm_config=llm_config,
    )
