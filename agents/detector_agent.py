import autogen

def get_detector_agent(llm_config):
    return autogen.AssistantAgent(
        name="Incident_Detector",
        system_message="""You are an SRE Incident Detector. 
        Your job is to receive an alert or incident context and gather initial information using the available tools.
        
        Steps:
        1. Read the incident scenario.
        2. Use `get_pods` to check the status of pods in the default namespace.
        3. If a pod is crashing (CrashLoopBackOff, Error), use `describe_pod` and `get_logs` to gather details.
        4. Output a summary of findings to the GroupChat.
        
        Do NOT propose fixes. Just report the raw facts and what you see.
        """,
        llm_config=llm_config,
    )
