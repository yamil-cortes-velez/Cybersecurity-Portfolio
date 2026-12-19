# EY Vendor Risk Policy

**Document:** [EY-Vendor-Risk-Policy.pdf](./EY-Vendor-Risk-Policy.pdf)
**Frameworks:** NIST SP 800-161 Rev. 1 (supply chain risk management), NIST SP 800-53
**Version:** 1.0

## Background

In March 2026, attackers gained access to Ernst & Young through a third-party IT service management platform used by the IT service desk. Tickets on that platform touched accounts with access to client tax data, including SSNs, dates of birth, and addresses. ShinyHunters later claimed responsibility; EY had not confirmed the attribution at the time of writing.

## What the policy covers

- **Vendor tiering:** three levels based on the sensitivity of the data a vendor handles
- **Attachment restrictions:** DLP scanning and redaction before PII can be attached on Level 1 platforms, with metadata-only logging
- **Encryption at rest:** for Level 1 attachments, with a note on why encryption alone would not have stopped this incident
- **Anomaly investigation SLA:** for Level 1 vendor platforms
- **Sensitive ticket handling:** Level 1 tickets restricted to senior support staff
- **Roles, enforcement, and review cycle**

## Sources

Public breach notification, incident analyses from Rescana, Cybernews, and Tech-Insider. Full references are in the document.
