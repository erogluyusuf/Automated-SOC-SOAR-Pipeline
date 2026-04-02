# System Architecture

## Data Flow Diagram

```mermaid
graph TD
    A[Attacker IP] -->|Malicious Activity| B(Wazuh Agent)
    B --> C{Wazuh SIEM Manager}
    C -->|Rule Match Trigger| D[SOAR Webhook]
    D --> E[virustotal_check.py]
    E -->|API Request| F[(VirusTotal Data)]
    F -->|Analyze Score| G{Decision Gate}
    G -->|Malicious| H[ufw_block.py]
    G -->|Clean| I[End Workflow]
    H --> J((UFW Firewall Blocked))
```

## Component Breakdown
* **SIEM (Wazuh):** Acts as the central logging and correlation engine.
* **SOAR:** The orchestrator executing the predefined incident response playbook.
* **Enrichment Script:** Ensures decisions are backed by global threat intelligence.
* **Remediation Script:** Executes secure, parameter-validated system commands to enforce containment.
