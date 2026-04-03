# Automated SOC & SOAR Pipeline 

## Executive Summary
This repository demonstrates a fully functional, automated Security Operations Center (SOC) pipeline. Designed to minimize Mean Time to Respond (MTTR) and reduce operational overhead, this project integrates SIEM detection capabilities with SOAR orchestration to achieve zero-touch incident remediation.

## Architecture Flow
1. **Detection:** Wazuh SIEM identifies malicious activities and generates high-fidelity alerts based on custom correlation rules.
2. **Orchestration:** A webhook triggers the SOAR platform (e.g., n8n/Shuffle).
3. **Enrichment:** The SOAR platform executes a Python-based integration with the VirusTotal API to evaluate the threat intelligence score of the source IP.
4. **Zero-Touch Remediation:** If the IP is verified as malicious, the pipeline dynamically injects a block rule into the UFW firewall, neutralizing the threat in seconds without human intervention.

## Key Features
* **Automated Threat Containment:** Eliminates manual intervention for verified threats.
* **Infrastructure as Code (IaC):** Modular scripts and configurations ready for enterprise deployment.
* **MITRE ATT&CK Mapping:** Detection rules are strategically mapped to industry-standard frameworks (e.g., T1110.001).
* **Extensible Design:** Easily adaptable architecture to accommodate additional EDR, NDR, or Threat Intel feeds.

## Documentation
* See `docs/architecture.md` for detailed data flow and architectural diagrams.
* See `docs/setup_guide.md` for deployment instructions.
