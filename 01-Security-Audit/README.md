
# 01 — Security Audit: Botium Toys

**Google Cybersecurity Professional Certificate | Guided Coursework**

---

## Project Overview

This project involved conducting a simulated internal IT security audit for Botium Toys, a fictional retail organization, as part of my Google Cybersecurity Professional Certificate training.

Using the provided business scenario, risk assessment report, and security control reference materials, I evaluated 14 security controls and 12 compliance-related practices, completing a total of 26 assessment items.

My assessment focused on identifying security and compliance gaps, analyzing associated organizational risks, and developing remediation recommendations to improve the organization's security posture.

The project applied foundational concepts from the NIST Cybersecurity Framework (CSF), security risk management, and regulatory compliance.

---

## Business Scenario

Botium Toys is a small U.S.-based retail business experiencing growth in its online marketplace.

As the organization expanded, concerns emerged regarding asset management, information security, business continuity, and compliance with domestic and international requirements.

The IT department initiated an internal security audit to evaluate existing safeguards and identify opportunities to reduce organizational risk.

---

## Audit Scope and Objectives

The audit covered the organization's security program, including:

- Employee workstations and mobile devices
- Internal networks and internet connectivity
- Business applications and databases
- E-commerce and inventory management systems
- Data storage and retention
- Legacy systems
- Physical facilities and warehouse assets

### Audit Objectives

- Evaluate existing administrative, technical, and physical security controls.
- Identify missing or inadequate security safeguards.
- Assess security and compliance gaps.
- Evaluate risks affecting sensitive information and business continuity.
- Recommend appropriate remediation measures.

---

## Audit Methodology

The assessment was conducted through a structured review of the provided business scenario and supporting documentation.

| Phase | Activity |
|---|---|
| Scope Review | Reviewed organizational assets, audit objectives, and business requirements. |
| Risk Assessment Review | Evaluated documented risks and the scenario-provided risk rating. |
| Controls Assessment | Evaluated 14 administrative, technical, and physical security controls. |
| Compliance Assessment | Reviewed 12 selected compliance-related practices. |
| Gap Analysis | Identified missing or inadequate security safeguards. |
| Remediation Planning | Developed recommendations to reduce identified risks. |

---

## Security Controls Assessment

The following table summarizes the security controls evaluated during the audit, with clarifications based on the original scenario.

| Security Control | Category | Assessment |
|---|---|---|
| Least privilege | Administrative | Not implemented |
| Disaster recovery plans | Administrative | Not implemented |
| Password policies | Administrative | Present but inadequate |
| Separation of duties | Administrative | Not implemented |
| Firewall | Technical | Implemented |
| Intrusion detection system (IDS) | Technical | Not implemented |
| Critical data backups | Technical | Not implemented |
| Antivirus software | Technical | Implemented |
| Legacy system maintenance | Technical | Present but inadequate |
| Customer payment card data encryption | Technical | Not implemented |
| Password management system | Technical | Not implemented |
| Physical locks | Physical | Implemented |
| CCTV surveillance | Physical | Implemented |
| Fire detection and prevention | Physical | Implemented |

---

## Compliance Assessment

The original coursework evaluated selected practices associated with the following standards, regulations, and assurance concepts.

| Area | Practices Reviewed | Marked Yes | Marked No |
|---|---:|---:|---:|
| Payment Card Industry Data Security Standard (PCI DSS) | 4 | 0 | 4 |
| General Data Protection Regulation (GDPR) | 4 | 2 | 2 |
| System and Organization Controls (SOC) | 4 | 2 | 2 |
| **Total** | **12** | **4** | **8** |

The assessment identified the greatest concentration of gaps among the reviewed PCI DSS practices, highlighting payment card data protection as a priority for remediation. Additional gaps in GDPR and SOC-related practices identified opportunities to strengthen data protection, access management, and organizational security controls.

These results represent responses to the original coursework checklist and do not constitute a formal compliance determination or independent assurance audit.

---

## Key Security Findings

| Finding | Associated Risk |
|---|---|
| Excessive employee access privileges | Unauthorized access and insider threats |
| Lack of customer payment card data encryption | Unauthorized disclosure of sensitive payment card information |
| Missing separation of duties | Fraud and unauthorized activity |
| Missing intrusion detection system | Undetected malicious network activity and delayed incident detection |
| Missing critical data backups | Data loss and limited recovery capabilities |
| Missing disaster recovery plans | Prolonged operational disruption and delayed restoration of critical services |
| Inadequate password policies | Account compromise |
| Inadequate asset classification | Insufficient protection of critical assets |
| Unstructured legacy system maintenance | Potential exploitation of unaddressed security vulnerabilities |
| Missing centralized password management | Increased risk of weak or reused passwords and account compromise |

---

## Remediation Recommendations

Based on the assessment findings, the following security improvements were recommended.

### Identity and Access Management

- Implement the principle of least privilege.
- Establish separation of duties.
- Restrict access to sensitive customer and business information.
- Strengthen password policies.
- Implement centralized password management.


### Data Protection

- Implement encryption to protect sensitive information, including customer payment card data.
- Improve asset inventory and data classification.
- Strengthen safeguards for customer and payment card information.

### Security Monitoring

- Implement an intrusion detection system.
- Establish scheduled legacy system monitoring and maintenance.
- Document maintenance and intervention procedures.

### Business Continuity and Recovery

- Establish disaster recovery plans.
- Implement regular backups of critical data.
- Define recovery procedures to support business continuity.

### Governance and Compliance

- Address identified compliance gaps.
- Strengthen security policies and procedures.
- Improve oversight of sensitive information and organizational assets.

---


## Project Results

### Original Coursework Results

| Metric | Result |
|---|---:|
| Security controls assessed | 14 |
| Controls marked present in original checklist | 6 |
| Controls marked absent in original checklist | 8 |
| Compliance practices assessed | 12 |
| Compliance practices marked Yes | 4 |
| Compliance practices marked No | 8 |
| Total assessment items | 26 |
| Scenario-provided risk score | 8/10 |

### Subsequent Technical Review Results

| Security Control Assessment | Count |
|---|---:|
| Implemented | 5 |
| Present but inadequate | 2 |
| Not implemented | 7 |
| **Total** | **14** |

The subsequent technical review refined the classifications of password policies and legacy system maintenance to more accurately reflect the conditions documented in the original business scenario.

These revised classifications represent a clarification of the original assessment findings rather than changes to the organization's security posture.

The original scenario identified a high level of organizational risk due to inadequate security controls, asset management weaknesses, and compliance gaps.

The assessment produced documented security findings and remediation recommendations intended to improve confidentiality, integrity, availability, and organizational resilience.

The recommended controls were not deployed because this project was a simulated assessment.

---

## Technical Review and Lessons Learned

A subsequent review of the original coursework identified opportunities to improve technical accuracy and strengthen my understanding of security auditing.

### Password Policies

The original checklist marked password policies as absent. However, the supporting scenario confirms that a password policy existed but contained inadequate requirements.

The appropriate assessment is therefore present but inadequate.

### Legacy System Maintenance

Legacy systems were monitored and maintained, but the organization lacked a regular maintenance schedule and clearly documented intervention procedures.

This demonstrates that the existence of a security control does not necessarily establish its effectiveness.

### NIST Cybersecurity Framework

The original coursework references the earlier five-function NIST Cybersecurity Framework:

- Identify
- Protect
- Detect
- Respond
- Recover

NIST CSF 2.0 introduced Govern as an additional function, emphasizing cybersecurity governance and organizational risk management.

### GDPR Breach Notification

The original coursework describes a plan to notify EU customers within 72 hours of a breach.

A subsequent technical review identified an important distinction between the notification requirements established under Articles 33 and 34 of the GDPR:

- **Article 33:** The controller must notify the relevant supervisory authority promptly and, where feasible, within 72 hours of becoming aware of a personal data breach, unless the breach is unlikely to pose a risk to individuals' rights and freedoms.
- **Article 34:** Affected individuals must be notified without undue delay when a personal data breach is likely to pose a high risk to their rights and freedoms, subject to applicable exceptions.

This distinction highlights the importance of understanding regulatory notification requirements when evaluating incident response procedures.

### SOC Reporting

SOC 1 and SOC 2 describe different categories of assurance reports, while Type I and Type II distinguish the scope and timeframe of control evaluations.

| Report Category | Primary Focus |
|---|---|
| SOC 1 | Service organization controls relevant to users' internal control over financial reporting. |
| SOC 2 | Controls evaluated against applicable trust services criteria, including security, availability, processing integrity, confidentiality, and privacy. |

| Report Type | Assessment Scope |
|---|---|
| Type I | Evaluates the system description and suitability of control design as of a specified date. |
| Type II | Also evaluates the operating effectiveness of controls over a specified period. |

These clarifications are documented separately to preserve the original coursework while demonstrating continued technical development.

---


## Skills Demonstrated

The following skills were applied during the original simulated security audit completed as part of the Google Cybersecurity Professional Certificate program.

| Skill Area | Practical Application |
|---|---|
| Security auditing | Evaluated organizational security controls. |
| Risk management | Reviewed documented risks and their potential business impact. |
| Gap analysis | Identified missing and inadequate safeguards. |
| Security governance | Evaluated policies, procedures, and organizational responsibilities. |
| Regulatory compliance | Reviewed selected PCI DSS and GDPR practices. |
| Access management | Evaluated least privilege and separation of duties. |
| Data protection | Assessed encryption and sensitive information safeguards. |
| Business continuity | Evaluated backup and disaster recovery requirements. |
| Technical documentation | Documented assessment findings and recommendations. |

---

## Project Documentation and References

### Completed Assignment

| Document | Description |
|---|---|
| [Controls and Compliance Checklist](./Assignment/Controls%20and%20compliance%20checklist.pdf) | Completed security controls and compliance assessment, including remediation recommendations. |

### Course-Provided Supporting Documents

| Document | Description |
|---|---|
| [Botium Toys — Scope, Goals, and Risk Assessment Report](./Supporting%20Documents/Botium%20Toys_%20Scope,%20goals,%20and%20risk%20assessment%20report.pdf) | Original fictional business scenario, audit scope, assets, and risk assessment. |
| [Control Categories](./Supporting%20Documents/Control%20categories.pdf) | Reference material covering security control categories, types, and purposes. |

---

### Technical References

The following resources support the subsequent technical review and are separate from the original course-provided materials.

| Reference | Purpose |
|---|---|
| [NIST Cybersecurity Framework (CSF) 2.0](https://doi.org/10.6028/NIST.CSWP.29) | Supports the clarification of the updated framework and the addition of the Govern function. |
| [General Data Protection Regulation (GDPR) — Articles 33 and 34](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) | Supports the clarification of personal data breach notification requirements. |

| [AICPA — System and Organization Controls (SOC)](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services/) | Supports the clarification of SOC report categories and assessment types. |

---

## Coursework Attribution

This project was completed as part of the Google Cybersecurity Professional Certificate program.

The fictional business scenario, assignment structure, risk assessment report, and supporting reference materials were provided by the training program.

My original coursework consisted of completing the Controls and Compliance Checklist, evaluating security controls and compliance-related practices, identifying security gaps, and developing remediation recommendations.

The subsequent technical review and additional technical references were incorporated after completing the original coursework to improve technical accuracy and demonstrate continued professional development.

---

[Return to Main Portfolio](../README.md)
