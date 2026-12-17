<div align="center">
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0A4049,100:0D7377&height=240&section=header&text=Waleed%20Arman&desc=Software%20Engineer&fontSize=64&fontAlignY=35&descAlignY=60&animation=fadeIn&fontColor=ffffff&descColor=E8F5F5" alt="Waleed Arman — Software Engineer" />

  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=20&pause=1200&color=23A7A4&center=true&vCenter=true&width=820&lines=An-Najah+National+University+Graduate;Build.+Test.+Improve." alt="Animated introduction" />

  <p>
    <img src="https://img.shields.io/badge/Graduated-2026-0D7377?style=for-the-badge" alt="Graduated in 2026" />
    <img src="https://img.shields.io/badge/Based%20In-Palestine-1B2A4A?style=for-the-badge" alt="Based in Palestine" />
    <img src="https://img.shields.io/badge/Jerusalem%20Hackathon-3rd%20Place-0D7377?style=for-the-badge" alt="Jerusalem Hackathon: third place" />
  </p>
</div>

<p align="center">
  <a href="https://github.com/sarthakvs/sarthakvs/blob/main/coding.gif">
    <img src="https://raw.githubusercontent.com/sarthakvs/sarthakvs/main/coding.gif" width="650" alt="Animated developer working at a multi-monitor programming workstation" />
  </a>
</p>

<p align="center"><img src="./assets/clawd-walk.svg" width="100%" alt="Animated Clawd mascot walking across a dotted line" /></p>

[Portfolio](https://waleed-arman-portfolio.vercel.app/) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/waleed-arman/) &nbsp;·&nbsp; [Email](mailto:armanwaleed89@gmail.com)

## About Me

I'm a **Software Engineer** and graduate of **An-Najah National University**, specializing in Software Engineering. My interests span full-stack web development, mobile applications, quality engineering, and artificial intelligence.

I build end-to-end applications with React, React Native, Laravel, and REST APIs, and develop automated tests for web, mobile, and API workflows. I'm also exploring AI systems, with knowledge of **Retrieval-Augmented Generation (RAG)** and AI-assisted development.

### Experience

- **GRIDS APP** — Full-Stack Development Internship
- **ASAL Technologies** — QA Engineering Internship
- **ASAL Technologies** — Advanced QA Automation Training

### Achievements & certifications

- **3rd Place — Jerusalem Hackathon** · September 2026
- Participated in the Innovation Hackathon and RAG Hackathon.
- **Full Stack Developer** — Udacity · 2026
- **Front End Web Developer** — Udacity · 2025
- **AI Fundamentals** · 2026

## `~/stack`

```yaml
frontend: [React, Angular, TypeScript, JavaScript, Tailwind CSS]
mobile:   [React Native, Expo, NativeWind]
backend:  [Laravel, PHP, Node.js, REST APIs]
testing:  [Java, Playwright, Appium, Cypress, TestNG, Postman]
data:     [Scala, Apache Spark, Apache Kafka]
ai:       [RAG fundamentals, AI-assisted development]
database: [MySQL, MongoDB, SQL]
tools:    [Git, Docker]
```

## `~/projects`

### Backend & full-stack development

**[BonWbondoq](https://github.com/waleedarman/BonWbondoq-backend)**  
Role-based operations API for inventory, roasting requests, distribution and employee approvals.  
`Laravel` · `Sanctum` · `REST API`

**[Lumixy](https://github.com/waleedarman/Lumixy-backend)**  
Service-provider marketplace API covering authentication, provider onboarding and approval workflows.  
`Laravel` · `Sanctum` · `REST API`

**[Technician Hiring Platform](https://github.com/waleedarman/Backend-THP)**  
Collaborative backend implementing job postings, bidding and user roles.  
`PHP` · `Laravel` · `REST API`

### Quality engineering

**[SauceDemo E2E Testing](https://github.com/waleedarman/SauceDemo-E2E-Testing-Playwright)**  
Automated browser tests covering login, cart, checkout and product sorting through reusable page objects.  
`Playwright` · `TypeScript` · `Page Object Model`

**[Appium Automation Framework](https://github.com/waleedarman/appium-automation-framework)**  
Android test automation using reusable screen objects, TestNG and UiAutomator2.  
`Java` · `Appium` · `TestNG`

### Data engineering

**[E-Commerce Sales Analysis](https://github.com/Mohamad-husain/E-Commerce-Sales-Analysis)**  
Collaborative streaming and batch analytics pipeline for retail transaction data. My contribution focused on benchmarking exact distinct counts against HyperLogLog++.  
`Scala` · `Kafka` · `Spark` · `MongoDB`

<details>
<summary><strong>View the data pipeline architecture</strong></summary>

```mermaid
flowchart LR
    source["Retail data"] --> kafka["Kafka"]
    kafka --> spark["Spark Streaming"]
    spark --> mongo["MongoDB"]
    mongo --> dashboard["Dashboard"]
    spark --> benchmark["HLL++ benchmark"]
    classDef tech fill:#163538,stroke:#3aaea1,color:#e8f8f4;
    class kafka,spark,mongo tech;
```

The pipeline processes transactions, calculates sales aggregates and stores results for the dashboard. My benchmark measured runtime, memory and approximation error.

</details>

### Web & mobile

- **[Arman Production](https://github.com/waleedarman/Arman-Production)** — Responsive creative studio website. `HTML` `CSS` `JavaScript`
- **[Wikipedia Android Automation](https://github.com/waleedarman/Wikipedia-Android-Automation)** — Android test automation. `Java` `Appium`

## `~/engineering`

```mermaid
flowchart LR
    A["Requirements"] --> B["Implementation"]
    B --> C["API & UI tests"]
    C --> D["Data validation"]
    D --> E["Review & refine"]
    E -. feedback .-> B
```

<details>
<summary><strong>How I approach automated testing</strong></summary>

```text
test/
├── setup              # Prepare test data and environment
├── page-objects       # Reusable page or screen interactions
├── scenarios          # Business workflows and edge cases
├── assertions         # Verify observed vs. expected behavior
└── cleanup            # Restore the test environment
```

I prefer reusable locators, meaningful assertions, isolated test cases, and verification across the UI, API and database when applicable.

</details>

## `~/activity`

<p align="center"><img src="./assets/orbital-contributions.svg" width="100%" alt="Animated orbital contribution calendar for Waleed Arman" /></p>

[Contribution activity](https://github.com/waleedarman#js-contribution-activity) · [All repositories](https://github.com/waleedarman?tab=repositories)
