# tools/kubectl_tool.py
import subprocess
import time
import json

class KubectlTool:
    def _run_cmd(self, cmd: list) -> str:
        """Helper to run shell commands safely"""
        try:
            # Running real shell commands
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            return f"Error running command {' '.join(cmd)}: {e.stderr.strip()}"

    def get_namespaces(self) -> str:
        """List all namespaces"""
        cmd = ["kubectl", "get", "namespaces"]
        return self._run_cmd(cmd)

    def get_pods(self, namespace: str = "default") -> str:
        """List pods in a specific namespace"""
        cmd = ["kubectl", "get", "pods", "-n", namespace]
        return self._run_cmd(cmd)

    def describe_pod(self, pod_name: str, namespace: str = "default") -> str:
        """Get details of a specific pod"""
        cmd = ["kubectl", "describe", "pod", pod_name, "-n", namespace]
        return self._run_cmd(cmd)

    def get_logs(self, pod_name: str, lines: int = 20, namespace: str = "default") -> str:
        """Get the last N lines of logs"""
        cmd = ["kubectl", "logs", pod_name, f"--tail={lines}", "-n", namespace]
        return self._run_cmd(cmd)

    def restart_deployment(self, deployment_name: str, namespace: str = "default") -> str:
        """Restart a deployment to refresh pods"""
        cmd = ["kubectl", "rollout", "restart", "deployment", deployment_name, "-n", namespace]
        result = self._run_cmd(cmd)
        # Wait briefly for K8s to process the request
        time.sleep(2) 
        return result

    def patch_deployment_resources(self, deployment_name: str, memory_limit: str, namespace: str = "default") -> str:
        """Patch the memory limit of a deployment"""
        # We use a JSON patch to surgically update the limits
        patch_json = json.dumps({
            "spec": {
                "template": {
                    "spec": {
                        "containers": [{
                            "name": deployment_name,
                            "resources": {
                                "limits": {"memory": memory_limit}
                            }
                        }]
                    }
                }
            }
        })
        
        cmd = ["kubectl", "patch", "deployment", deployment_name, "-n", namespace, "--type=merge", "-p", patch_json]
        return self._run_cmd(cmd)