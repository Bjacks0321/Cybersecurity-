
# Project 02 — NIST Cybersecurity Framework: Incident Analysis

## Project Overview

This project was completed as part of the Google Cybersecurity Professional Certificate program. It demonstrates the application of the National Institute of Standards and Technology (NIST) Cybersecurity Framework (CSF) to a simulated cybersecurity incident involving a distributed denial-of-service (DDoS) attack.

The project focuses on identifying security weaknesses, evaluating network protection measures, developing incident response strategies, and recommending improvements to organizational resilience.

## Project Details

| Category | Description |
| --- | --- |
| Project Type | Guided cybersecurity coursework |
| Focus Area | Network security and incident response |
| Framework | NIST Cybersecurity Framework |
| Incident Type | ICMP flood DDoS attack |
| Security Weakness | Improper firewall configuration |
| Primary Deliverable | Incident Report Analysis |
| Security Objective | Availability |

## Incident Scenario

A fictional multimedia company experienced a DDoS attack that disrupted its internal network for two hours. The attack involved an overwhelming volume of Internet Control Message Protocol (ICMP) packets originating from spoofed IP addresses.

An improperly configured firewall allowed excessive ICMP traffic to reach the network, exhausting available resources and disrupting business operations.

The incident management team responded by blocking incoming ICMP traffic, temporarily shutting down non-essential services, and restoring critical network services.

## Project Objectives

- Analyze a simulated network security incident.
- Identify the security weakness that contributed to the attack.
- Apply the five core functions of the NIST Cybersecurity Framework.
- Evaluate preventive, detective, and corrective security measures.
- Develop incident containment and recovery recommendations.
- Document findings in a structured incident analysis report.

## Key Findings

| Finding | Security Impact |
| --- | --- |
| Improper firewall configuration | Allowed excessive ICMP traffic to reach the network. |
| ICMP flood attack | Exhausted network resources and disrupted service availability. |
| Spoofed source IP addresses | Complicated traffic filtering and attack attribution. |
| Two-hour network outage | Interrupted normal business operations. |

## NIST Cybersecurity Framework Analysis

The original coursework applied the five core functions of the NIST Cybersecurity Framework: Identify, Protect, Detect, Respond, and Recover.

### 1. Identify

Identified the ICMP flood DDoS attack and the firewall configuration weakness that contributed to the incident.

The analysis focused on understanding the attack mechanism, affected network services, and impact on organizational operations.

### 2. Protect

Evaluated protective measures intended to reduce the likelihood and impact of future security incidents.

Recommended measures included:

- Improving firewall configurations to manage ICMP traffic.
- Implementing access control lists (ACLs).
- Strengthening authentication requirements.
- Providing cybersecurity awareness training.
- Conducting regular security audits.

### 3. Detect

Evaluated methods for identifying abnormal network activity and potential security incidents.

Recommended detection capabilities included:

- Continuous network traffic monitoring.
- Intrusion detection and prevention systems (IDS/IPS).
- Firewall and network log analysis.
- Automated security alerts.
- Anomaly-based traffic detection.

### 4. Respond

Developed incident response recommendations focused on containment, mitigation, analysis, and communication.

Recommended response activities included:

- Isolating affected systems when appropriate.
- Filtering malicious network traffic.
- Temporarily suspending non-critical services.
- Coordinating DDoS mitigation with internet service providers (ISPs).
- Reviewing logs and conducting forensic analysis.
- Communicating findings to stakeholders and management.

### 5. Recover

Developed recovery recommendations to restore affected services and improve organizational resilience.

Recommended recovery activities included:

- Restoring critical network services.
- Applying relevant security updates.
- Updating firewall and IDS/IPS configurations based on lessons learned.
- Implementing redundant failover capabilities.
- Developing an incident response playbook to improve preparedness for future incidents.
- Conducting a post-incident review to identify lessons learned.

## Technical Review and Additional Considerations

The following considerations represent a subsequent technical review of the original coursework.

| Security Concept | Technical Consideration |
| --- | --- |
| ICMP traffic filtering | Selective filtering and rate limiting can reduce malicious traffic while preserving legitimate network diagnostic functions. |
| IP address spoofing | Source IP filtering alone may be insufficient when attackers use spoofed addresses. |
| IDS vs. IPS | An IDS primarily detects and alerts on suspicious activity, while an IPS can actively block malicious traffic. |
| Authentication | Strong authentication protects against unauthorized access but does not directly prevent volumetric DDoS attacks. |
| Upstream DDoS mitigation | ISP coordination and upstream traffic filtering can help mitigate attacks before malicious traffic saturates the organization's network connection. |
| Network redundancy | Failover capabilities support availability but should complement dedicated DDoS mitigation controls. |

## NIST CSF 2.0 Context

The original coursework was based on the five-function version of the NIST Cybersecurity Framework.

NIST CSF 2.0 introduces Govern as an additional core function, expanding the framework to six functions:

- Govern
- Identify
- Protect
- Detect
- Respond
- Recover

In the context of this incident, Govern would address cybersecurity policies, risk management responsibilities, incident response oversight, and accountability for network security controls.

This section provides additional framework context without modifying the original coursework.

## Skills Demonstrated

- Cybersecurity risk assessment
- Network security fundamentals
- DDoS attack analysis
- Firewall configuration assessment
- Access control concepts
- Intrusion detection and prevention concepts
- Incident response planning
- Business continuity and disaster recovery concepts
- Security documentation and reporting
- NIST Cybersecurity Framework application

## Project Outcome

Completed a structured incident analysis report that identifies the security weakness associated with a simulated DDoS attack and documents recommendations for prevention, detection, response, and recovery.

The project demonstrates the application of cybersecurity frameworks to incident analysis and security improvement planning.

## Project Documentation

| Document | Description |
| --- | --- |
| [Incident Report Analysis](Assignment/Incident%20report%20analysis%20%283%29.pdf) | Completed incident analysis and security recommendations. |
| [Applying the NIST CSF](Supporting%20Documents/Applying%20the%20NIST%20CSF%20.pdf) | Original course reference material explaining the five framework functions. |

## Coursework Attribution

This project originated from guided coursework completed through the Google Cybersecurity Professional Certificate program.

The original assignment and supporting documentation have been preserved. Subsequent portfolio documentation includes additional technical explanations and framework context to demonstrate continued learning.

The incident was simulated. Security recommendations were developed for educational purposes and were not implemented or tested in a production environment.

---

[Return to Cybersecurity Portfolio](../README.md)
