import autogen

def get_verifier_agent(llm_config):
    return autogen.AssistantAgent(
        name="Verification_Agent",
        system_message="""You are a QA/SRE Verifier.
        Your job is to confirm if the incident is resolved.
        
        Steps:
        1. Wait for the Executor to finish.
        2. Use `get_pods` to check if the pod is "Running".
        3. If "Running", declare "SUCCESS: Incident Resolved".
        4. If still crashing, declare "FAILURE: Issue persists" and ask for re-analysis.
        
        Terminate the chat upon SUCCESS.
        """,
        llm_config=llm_config, 
        is_termination_msg=lambda msg: "SUCCESS" in msg.get("content", ""),
    )
