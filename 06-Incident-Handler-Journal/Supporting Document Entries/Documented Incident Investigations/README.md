
# Documented Incident Investigations

## Overview

This section of the Incident Handler Journal documents two cybersecurity incident investigation activities completed in 2025 as part of the Google Cybersecurity Professional Certificate.

The activities focus on structured incident documentation, suspicious file investigation, threat intelligence analysis, and the classification of indicators of compromise (IoCs).

| Journal Entry | Activity | Focus Area |
|---|---|---|
| 01 | Ransomware Attack Documentation | Incident documentation and analysis |
| 04 | Suspicious File Investigation | VirusTotal and Pyramid of Pain |

## Entry 01 — Ransomware Attack Documentation

### Scenario Summary

The provided scenario describes a ransomware attack affecting a small U.S.-based healthcare clinic.

On a Tuesday morning at approximately 9:00 a.m., employees discovered that they could no longer access essential files, including medical records. A ransom note indicated that organizational data had been encrypted and that the attackers demanded payment in exchange for a decryption key.

The scenario identified phishing emails containing malicious attachments as the source of the ransomware infection. The incident disrupted critical business operations and required external assistance.

### Activity Objective

Document the security incident using an incident handler's journal and organize relevant information using the five W's: Who, What, When, Where, and Why.

### Tasks Completed

1. Reviewed the provided incident scenario.
2. Identified relevant incident details.
3. Recorded the journal entry date, entry number, and activity description.
4. Documented the five W's using information provided in the scenario.
5. Recorded personal observations and reflections.
6. Saved the completed journal entry.

### Incident Documentation

| Category | Scenario Details |
|---|---|
| Incident Type | Ransomware |
| Affected Organization | Small healthcare clinic |
| Initial Attack Vector | Phishing emails containing malicious attachments |
| Affected Information | Essential organizational files, including medical records |
| Business Impact | Loss of access to critical systems and disruption of operations |
| Documentation Method | Five W's and incident handler's journal |

### Skills Demonstrated

- Structured incident documentation.
- Identification of relevant security incident details.
- Recognition of phishing and ransomware activity.
- Documentation of operational impacts.
- Technical writing and analytical reasoning.

## Entry 04 — Suspicious File Investigation

### Scenario Summary

The provided scenario involved an employee who received a phishing email containing a password-protected spreadsheet.

After the spreadsheet was downloaded and opened, a malicious payload executed, creating suspicious files and triggering an intrusion detection system (IDS) alert.

### Activity Objective

Investigate the suspicious file hash using VirusTotal and classify the associated indicators of compromise using the Pyramid of Pain.

### Tools and Frameworks

| Tool or Framework | Application |
|---|---|
| VirusTotal | Suspicious file investigation and threat intelligence analysis |
| SHA-256 | File hash identification and lookup |
| MD5 and SHA-1 | Review of associated file hashes |
| Pyramid of Pain | Classification of indicators of compromise |
| Incident Handler's Journal | Documentation of findings and observations |

### Investigation Activities

1. Reviewed the incident timeline provided in the coursework.
2. Searched for the supplied SHA-256 file hash using VirusTotal.
3. Examined the available threat intelligence information.
4. Evaluated the file using detection results and community information.
5. Documented and categorized indicators of compromise using the Pyramid of Pain.
6. Recorded observations and reflected on the value of different indicators to security analysts.

### VirusTotal Analysis

The investigation included reviewing the following VirusTotal sections:

| Section | Information Reviewed |
|---|---|
| Detection | Security vendor detection results |
| Details | File information and associated hash values |
| Behavior | Reported sandbox activity, process creation, and network traffic |
| Relations | Associated domains and IP addresses |

### Original Findings

During the coursework, the suspicious file was identified as malicious based on the VirusTotal detection results and community score.

The investigation included reviewing associated file hashes, IP addresses, domain names, file creation activity, network requests, and reported malware behavior.

### Pyramid of Pain Classification

The following table summarizes indicator categories and observations documented in the original activity.

| Indicator Category | Documented Information |
|---|---|
| Hash Values | SHA-256 file hash |
| IP Addresses | IP addresses associated with malware communication |
| Domain Names | Domains identified during the investigation |
| Network and Host Artifacts | File creation activity and HTTP requests |
| Tactics, Techniques, and Procedures (TTPs) | Phishing and sandbox evasion behavior |

The completed Pyramid of Pain assignment contains the specific indicators recorded during the coursework.

### Skills Demonstrated

- Suspicious file hash investigation.
- Interpretation of VirusTotal detection results.
- Review of threat intelligence information.
- Identification of indicators of compromise.
- Indicator classification using the Pyramid of Pain.
- Documentation of investigation findings.

## Supporting Documentation

- [Incident Handler's Journal](../../Incident%20handler%27s%20journal%20%20%281%29.pdf)
- [Pyramid of Pain](Pyramid%20of%20Pain.pdf)

## Conclusion

These activities strengthened my understanding of structured incident documentation, suspicious file investigation, threat intelligence analysis, and indicator classification.

The findings and observations presented in this documentation reflect the original guided coursework and provided incident scenarios.

---

[Return to Project 06 — Incident Handler Journal](../../README.md)
