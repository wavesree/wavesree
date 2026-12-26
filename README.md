<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Reema A A Awad. SOC analyst, GRC and cyber risk, VAPT, and incident response. Abu Dhabi. Available immediately." src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://reema-awad.vercel.app"><strong>Portfolio</strong></a>
  ·
  <a href="https://reema-awad.vercel.app/assets/cv/Reema_A_A_Awad_CV.pdf"><strong>CV</strong></a>
  ·
  <a href="https://reema-awad.vercel.app/assets/cv/Reema_A_A_Awad_CV_ATS.pdf">ATS CV</a>
  ·
  <a href="https://www.linkedin.com/in/reema-a-a-awad/">LinkedIn</a>
  ·
  <a href="mailto:ask.reemaawad@gmail.com">Email</a>
  ·
  <a href="https://www.youtube.com/@wavesreema">YouTube</a>
</p>

Final-year Cybersecurity Engineering student at Al Ain University, expected May 2027, with 121 of 123 credit hours complete. I finished a cybersecurity internship at CyberGate Defense across the SOC, the GRC risk team, and VAPT. I work from evidence: a log, a screenshot, a control, or a test result, then the risk and the fix in plain words.

| Result | Where |
|---|---|
| **1st** | Immersive Labs SOC leaderboard, CyberGate Defense, 2026 |
| **Top 20** | ATRC Advanced Technology Pioneers national finalist, FlexiPath, EDGE Group track |
| **3rd** | Rise of the Elites CTF, Al Ain University, 2025 |
| **5th** | 10 Days of AI Hacking, Bug Bounty and Beyond, December 2026 |

## For a hiring manager

| Topic | Detail |
|---|---|
| **Looking for** | Full-time SOC, GRC and cyber risk, VAPT, or cloud security roles in the UAE |
| **Start** | Immediately. Abu Dhabi |
| **Recent work** | Cybersecurity intern, CyberGate Defense, September to December 2026 |
| **Study** | B.Sc. Cybersecurity Engineering, Al Ain University, 2023 to May 2027 |
| **Languages** | Arabic (native), English (fluent), Turkish (intermediate) |

## Selected work

### Reeisawake · open source · solo

A keep-awake tool for a laptop that is running AI agents with the lid closed. Risky commands are checked against 19 rules mapped to MITRE ATT&CK. A risky command waits for approval from the phone, with a 6-digit code when MFA is on. 24 controls are mapped to the UAE IA Standard, Dubai ISR, UAE PDPL, ISO 27001, ISO 42001, and NIST CSF. Current release: [v1.0.16](https://github.com/wavesree/reeisawake/releases/tag/v1.0.16). Mac is the tested host. Windows is experimental. Linux is planned.

[Source](https://github.com/wavesree/reeisawake) · [Website](https://wavesree.github.io/reeisawake/) · [7-minute tour](https://youtu.be/5b6y3fpVqxk) · [Guide](https://wavesree.github.io/reeisawake/guide/)

### CloudPath · Capstone I · project lead

CloudPath finds chains of ordinary AWS permissions that end in administrator access, scores each path from 0 to 100 with the reasons visible, and tests a fix on a copy first. The scanner only reads the account. Capstone II is next.

On a sample lab account it found 20 paths: 4 critical, 10 high, and 6 medium, with a top score of 98.8. Six edits closed all 20 paths, and no legitimate action was broken. All 19 lab scenarios were classified correctly. The engine checks 18 privilege-escalation techniques.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cloudpath-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/cloudpath-light.svg">
    <img alt="Example path: intern-dev passes a role, a new Lambda runs as a stronger role, LambdaOpsRole attaches administrator access to itself." src="./assets/cloudpath-dark.svg" width="100%">
  </picture>
</p>

The path in the diagram: `intern-dev` can pass a role, a new Lambda runs as a stronger role, and `LambdaOpsRole` attaches administrator access to itself.

[Project site](https://cloudpath-reema.vercel.app) · [Prototype](https://cloudpath-iam.vercel.app) · [Film](https://youtu.be/jnt2cfHUoFk)

Python, FastAPI, boto3, NetworkX, React, D3.js, Docker, AWS IAM, STRIDE.

### Reeguard · private toolkit

Reeguard is the private toolkit I use to check my own projects before they ship: secrets, risky code, weak settings, scoped tests, log alerts, and a VAPT-style report mapped to ISO 27001, NIST CSF, UAE IA, and OWASP. The repository stays private because it holds attack knowledge. The public page is an overview only.

[Safe overview](https://reeguard.vercel.app/)

### FlexiPath · national finalist, Top 20

FlexiPath keeps a drone's control link alive while it moves between Wi-Fi, 5G, and satellite, by switching before the current link fails. It was a Top 20 national finalist at ATRC Advanced Technology Pioneers 2026, on the EDGE Group track, at the 8th NSTI Festival in Al Ain. Certificate of Appreciation from the Ministry of Education and ATRC, November 2026. My role on the team was presentations.

[Live demo and simulator](https://flexipath.vercel.app) · [Video](https://youtu.be/5oj8w7xFeQA)

## Experience

**CyberGate Defense · Abu Dhabi · September to December 2026**  
Cybersecurity intern: SOC, GRC risk, and VAPT. First on the Immersive Labs SOC trainee leaderboard. On-the-job training certificate received.

- Triage and investigation in IBM QRadar and Microsoft Defender for Endpoint, including false-positive review and FortiSOAR response steps.
- Phishing and malware analysis with ANY.RUN, VirusTotal, MXToolbox, and CyberChef. IOC extraction, timelines, and reports with a risk rating.
- KQL and AQL hunts, plus correlation rules mapped to MITRE ATT&CK.
- Nessus scans, with findings confirmed in labs using Burp Suite and Metasploit, then ranked by CVSS and business risk.
- Client GRC assessments on the DXF platform against the UAE IA Standard, DESC ISR, and ISO 27001: evidence review, maturity ratings, risk registers, statements of applicability, remediation plans, and vendor risk.

## Tools

| Area | What I use |
|---|---|
| **SOC and detection** | Microsoft Sentinel (KQL), IBM QRadar (AQL), Microsoft Defender for Endpoint, Azure Data Explorer, Splunk, Snort, Wireshark, FortiSOAR |
| **Investigation** | ANY.RUN, VirusTotal, MXToolbox, CyberChef, Windows, Linux, and memory forensics |
| **VAPT and AppSec** | Nessus, Burp Suite, Metasploit, Nmap, SQLMap, Hashcat, John the Ripper, OWASP Top 10, Semgrep, Bandit, Gitleaks, Trivy, Suricata |
| **GRC** | UAE IA Standard, DESC ISR, ISO 27001, ISO 31000, NIST CSF, UAE PDPL, DXF GRC, risk registers, statements of applicability, vendor risk |
| **Cloud and build** | AWS IAM, Azure WAF, Python, FastAPI, boto3, NetworkX, React, D3.js, SwiftUI, PowerShell, Bash, SQL, PostgreSQL, Docker, Git |
| **Frameworks** | MITRE ATT&CK, Cyber Kill Chain, CVSS, STRIDE, OWASP Top 10 for LLMs |

## Training and recognition

| Topic | Detail |
|---|---|
| **Certificates** | CyberGate Academy on-the-job training, Soft Skills and Security Operations, September to December 2026. [10 Days of AI Hacking](https://bugbountybeyond.com/10-days/certificate/Ty5kyzar60YnrgCWtZKC8Q), Bug Bounty and Beyond, December 2026, finished 5th. [TryHackMe Pre Security](https://tryhackme.com/certificate/THM-XTEIET4DXK), 2026. |
| **Training certificates** | CEH v13 and CHFI v11, EC-Council, February 2026. Training certificates only. |
| **In progress** | eJPT, INE Security. |
| **Labs** | Immersive Labs: SOC, SIEM, KQL, threat hunting, DFIR, malware, and WAF. Hands-on training, no certificate. |
| **Competitions** | Rise of the Elites CTF, 3rd place, Al Ain University, 2025. CyberX Day CTF, 2026. picoCTF, 2026. |

## More projects

**CyberThorn, 2025.** A simulated smart-grid range where players attack and defend industrial control systems in isolated labs, with CTF flags, automatic checking, and a live leaderboard. Python, FastAPI, React, Docker, PostgreSQL, MQTT.

**Azure WAF lab, 2026.** Project lead of a team of four, for the Intrusion Analysis course. A test web app was protected with Azure WAF against SQL injection and XSS: attacks in Detection mode, then Prevention mode and custom blocking rules.

**Cyber Educational Lab Platform, 2024.** Project lead. Hands-on OWASP Top 10 labs with severity scoring, fix-it exercises, and a forensics dashboard for logs and user actions.

## How I work

Every finding is tied to evidence. The write-up says what it means, how likely it is, how bad it is, and which fix comes first. I lead the plan, the deadline, and the presentation, and I keep the report readable for the person who has to act on it.

## Contact

[Portfolio and CV](https://reema-awad.vercel.app) · [LinkedIn](https://www.linkedin.com/in/reema-a-a-awad/) · [ask.reemaawad@gmail.com](mailto:ask.reemaawad@gmail.com)

The phone number is on the CV.
