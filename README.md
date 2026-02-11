# Autonomous DevOps Incident Response System

This project implements a multi-agent system using Microsoft AutoGen to autonomously detect, analyze, remediate, and verify DevOps incidents in a mocked Kubernetes environment.

## Architecture

The system consists of 5 collaborating agents:
1.  **Incident Detector**: Monitors metrics/logs to identify anomalies.
2.  **RCA Agent**: Analyzes logs to find the root cause.
3.  **Solution Architect**: Proposes a remediation plan.
4.  **Automation Executor**: Executes the plan (mocked kubectl).
5.  **Verification Agent**: Validates system health.

## Setup

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
2.  Set up your OpenAI API key:
    - Create an `OAI_CONFIG_LIST` file or set the `OPENAI_API_KEY` environment variable.

## Usage

Run the main orchestration script:
```bash
python main.py
```

This will load the sample scenario and start the agent collaboration loop.
