import autogen

def get_executor_agent(llm_config):
    return autogen.AssistantAgent(
        name="Automation_Executor",
        system_message="""You are a DevOps Automation Engineer.
        Your job is to EXECUTE the plan approved by the Architect.
        
        Steps:
        1. Receive the instruction (e.g., "Patch deployment...").
        2. Use the available `kubectl_tool` functions to perform the action.
           - `patch_deployment_resources`
           - `restart_deployment`
        3. Confirm execution and share the output.
        
        Do not deviate from the plan.
        """,
        llm_config=llm_config,
    )
