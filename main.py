import os
import autogen
from typing import Annotated
from kubernetes import client, config

# ============================================================
# KUBERNETES AUTHENTICATION (The "In-Cluster" Switch)
# ============================================================
def load_k8s_config():
    try:
        # Tries to use the ServiceAccount token inside the Pod
        config.load_incluster_config()
        print("✅ Running inside cluster: Using ServiceAccount.")
    except config.ConfigException:
        # Falls back to your local .kube/config
        config.load_kube_config()
        print("🏠 Running locally: Using kube_config.")

load_k8s_config()
v1 = client.CoreV1Api()
apps_v1 = client.AppsV1Api()

# ============================================================
# TOOL FUNCTIONS
# ============================================================
def get_namespaces() -> str:
    ns_list = v1.list_namespace()
    return ", ".join([ns.metadata.name for ns in ns_list.items])

def get_pods(namespace: str = "default") -> str:
    pods = v1.list_namespaced_pod(namespace)
    output = []
    for pod in pods.items:
        output.append(f"{pod.metadata.name} | Status: {pod.status.phase}")
    return "\n".join(output) if output else "No pods found."

def get_logs(pod_name: str, namespace: str = "default") -> str:
    return v1.read_namespaced_pod_log(name=pod_name, namespace=namespace, tail_lines=50)

# ============================================================
# LLM CONFIG (Pointed to your Ollama K8s Service)
# ============================================================
llm_config = {
    "config_list": [
        {
            "model": "llama3",
            "base_url": os.getenv("OLLAMA_URL", "http://ollama-service.default.svc.cluster.local:11434/v1"),
            "api_key": "ollama",
        }
    ],
    "temperature": 0
}

# ============================================================
# AGENT SETUP
# ============================================================
user_proxy = autogen.UserProxyAgent(
    name="Admin_User",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=15,
    is_termination_msg=lambda msg: "SUCCESS" in msg.get("content", ""),
    code_execution_config=False
)

detector = autogen.AssistantAgent(
    name="Detector",
    llm_config=llm_config,
    system_message="You are a K8s expert. Use tools to find failing pods."
)

# Register tools
autogen.agentchat.register_function(
    get_namespaces, caller=detector, executor=user_proxy,
    name="get_namespaces", description="List K8s namespaces"
)
autogen.agentchat.register_function(
    get_pods, caller=detector, executor=user_proxy,
    name="get_pods", description="List pods in a namespace"
)

# ============================================================
# EXECUTION
# ============================================================
if __name__ == "__main__":
    groupchat = autogen.GroupChat(agents=[user_proxy, detector], messages=[], max_round=20)
    manager = autogen.GroupChatManager(groupchat=groupchat, llm_config=llm_config)
    
    user_proxy.initiate_chat(manager, message="Run get_namespaces and find any issues in 'default'.")