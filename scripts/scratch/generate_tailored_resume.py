import os

html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Amudheswaran Sankaranarayanan - AI Engineer Resume</title>
  <style>
    /* ==========================================================================
       ATS-Optimized & Print-Ready Stylesheet
       - Deterministic single-column layout for ATS parser accuracy
       - Standard web-safe typography (Arial / Helvetica)
       - Semantic HTML5 structure with body-level contact info for parser reliability
       - Native list bullets (no CSS pseudo-elements or Unicode glyph hacks)
       - Clean direct hyperlinks without redirect tracking parameters
       ========================================================================== */

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: Arial, "Helvetica Neue", Helvetica, sans-serif;
      font-size: 8.8pt;
      line-height: 1.28;
      color: #111827;
      background-color: #ffffff;
      padding: 18px 26px;
      max-width: 850px;
      margin: 0 auto;
    }

    a {
      color: #1d4ed8;
      text-decoration: none;
    }

    a:hover {
      text-decoration: underline;
    }

    /* Header Section */
    .header {
      border-bottom: 1.4px solid #111827;
      padding-bottom: 4px;
      margin-bottom: 6px;
      text-align: center;
    }

    h1 {
      font-size: 17pt;
      font-weight: 700;
      letter-spacing: 0.5px;
      color: #111827;
      text-transform: uppercase;
      margin-bottom: 2px;
    }

    .title-subheading {
      font-size: 9.1pt;
      font-weight: 600;
      color: #374151;
      margin-bottom: 3px;
    }

    .contact-info {
      font-size: 8.4pt;
      color: #4b5563;
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 7px;
      align-items: center;
    }

    .contact-info span {
      display: inline-block;
    }

    .separator {
      color: #9ca3af;
      user-select: none;
    }

    /* Section Structure */
    section {
      margin-bottom: 6px;
    }

    h2 {
      font-size: 9.8pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: #111827;
      border-bottom: 1.1px solid #9ca3af;
      padding-bottom: 1.5px;
      margin-bottom: 3.5px;
    }

    .summary-text {
      font-size: 8.5pt;
      color: #1f2937;
      line-height: 1.28;
      text-align: justify;
    }

    /* Skills Block */
    .skills-block {
      display: flex;
      flex-direction: column;
      gap: 1.8px;
    }

    .skills-item {
      font-size: 8.3pt;
      color: #1f2937;
      line-height: 1.25;
    }

    .skills-item strong {
      color: #111827;
    }

    /* Experience Items */
    .experience-item {
      margin-bottom: 5px;
      page-break-inside: avoid;
    }

    .job-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 1px;
    }

    .job-title-company {
      font-size: 9pt;
      color: #111827;
    }

    .role-title {
      font-weight: 700;
      color: #111827;
    }

    .company-name {
      font-weight: 600;
      color: #374151;
    }

    .job-dates {
      font-size: 8.4pt;
      font-weight: 600;
      color: #374151;
      text-align: right;
      white-space: nowrap;
    }

    /* Bullet Lists */
    ul.bullet-list {
      list-style-type: disc;
      padding-left: 15px;
      margin-top: 1px;
    }

    ul.bullet-list li {
      margin-bottom: 1.8px;
      line-height: 1.25;
      color: #1f2937;
      text-align: left;
    }

    /* Education */
    .education-item {
      margin-bottom: 2px;
      page-break-inside: avoid;
    }

    .education-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }

    .degree {
      font-size: 8.9pt;
      font-weight: 700;
      color: #111827;
    }

    .school {
      font-size: 8.9pt;
      font-weight: 600;
      color: #374151;
    }

    .edu-dates {
      font-size: 8.4pt;
      font-weight: 600;
      color: #374151;
      text-align: right;
      white-space: nowrap;
    }

    .coursework {
      margin-top: 1px;
      font-size: 8.1pt;
      color: #374151;
      line-height: 1.24;
    }

    .coursework strong {
      color: #111827;
    }

    /* Print Optimization */
    @media print {
      body {
        padding: 0;
        max-width: 100%;
        font-size: 8.6pt;
        line-height: 1.24;
      }

      .header {
        margin-bottom: 4px;
        padding-bottom: 2px;
      }

      h1 {
        font-size: 16pt;
      }

      h2 {
        font-size: 9.4pt;
        margin-bottom: 2.5px;
      }

      section {
        margin-bottom: 4.5px;
      }

      .summary-text {
        font-size: 8.3pt;
        line-height: 1.24;
      }

      .skills-item {
        font-size: 8.1pt;
        line-height: 1.20;
      }

      .experience-item {
        margin-bottom: 4px;
        page-break-inside: avoid;
      }

      ul.bullet-list {
        padding-left: 13px;
      }

      ul.bullet-list li {
        font-size: 8.1pt;
        margin-bottom: 1.4px;
        line-height: 1.22;
      }

      .education-item {
        margin-bottom: 1px;
      }

      .degree, .school {
        font-size: 8.6pt;
      }

      .coursework {
        font-size: 7.9pt;
        line-height: 1.22;
      }

      @page {
        size: letter;
        margin: 0.20in 0.30in 0.18in 0.30in;
      }
    }
  </style>
</head>
<body>

  <!-- ==================== HEADER / CONTACT INFO ==================== -->
  <div class="header">
    <h1>Amudheswaran Sankaranarayanan</h1>
    <div class="title-subheading">
      AI Engineer &bull; Agentic Systems, MCP Integration &amp; Cloud Infrastructure (AWS &amp; GCP)
    </div>
    <div class="contact-info">
      <span>+1 (716) 936-4552</span>
      <span class="separator">|</span>
      <span><a href="mailto:amudheswaran.professional@gmail.com">amudheswaran.professional@gmail.com</a></span>
      <span class="separator">|</span>
      <span><a href="https://www.linkedin.com/in/amudheswaran/" target="_blank" rel="noopener noreferrer">linkedin.com/in/amudheswaran</a></span>
      <span class="separator">|</span>
      <span><a href="https://github.com/AMX0013" target="_blank" rel="noopener noreferrer">github.com/AMX0013</a></span>
    </div>
  </div>

  <!-- ==================== PROFESSIONAL SUMMARY ==================== -->
  <section id="summary">
    <h2>Professional Summary</h2>
    <p class="summary-text">
      AI Engineer with 4 years of experience architecting autonomous agent harnesses, Model Context Protocol (MCP) integrations, and distributed backend pipelines across hybrid cloud environments (AWS &amp; GCP). Shipped production multi-agent systems using LangGraph, Python (FastAPI), and NestJS, implementing custom MCP servers and clients, SCIM-based identity provisioning, and enterprise API connectors (REST, OAuth 2.0). Proven track record benchmarking cloud vs. local LLM serving (SGLang, vLLM), building golden evaluation suites, and partnering directly with business teams during live POCs to translate complex workflows into scalable agent architectures.
    </p>
  </section>

  <!-- ==================== TECHNICAL SKILLS ==================== -->
  <section id="skills">
    <h2>Technical Skills</h2>
    <div class="skills-block">
      <div class="skills-item">
        <strong>Agentic AI &amp; Orchestration:</strong> LangGraph, LangChain, Multi-Agent Systems, DAG Orchestration, Reflection Loops, Tool-Calling, Structured Outputs (Pydantic), Model Routing
      </div>
      <div class="skills-item">
        <strong>MCP &amp; Enterprise Integration:</strong> Model Context Protocol (MCP Servers &amp; Clients), SCIM Identity Provisioning, REST APIs, OAuth 2.0, Webhooks, SAP &amp; SaaS Connectors (ServiceNow, Jira, Salesforce)
      </div>
      <div class="skills-item">
        <strong>Languages &amp; Frameworks:</strong> Python (FastAPI, Pydantic, SQLAlchemy), TypeScript, Node.js, NestJS, SQL, Rust (Tokio, Axum), Go, Java (Spring Boot)
      </div>
      <div class="skills-item">
        <strong>Cloud Platforms (AWS vs. GCP):</strong> AWS (AgentCore, EKS, CloudWatch, SQS, Lambda, IAM) vs. GCP (GKE GPU Node Pools, Cloud Run, Cloud Monitoring, Pub/Sub), Docker, Kubernetes
      </div>
      <div class="skills-item">
        <strong>Inference, Evals &amp; Distributed Systems:</strong> SGLang &amp; vLLM (RadixAttention Prefix Caching), Local &amp; Cloud LLMs, LLM-as-a-Judge Evals, Apache Kafka, Flink, Debezium CDC, ClickHouse, Redis, OpenTelemetry
      </div>
    </div>
  </section>

  <!-- ==================== PROFESSIONAL EXPERIENCE ==================== -->
  <section id="experience">
    <h2>Professional Experience</h2>

    <!-- Terralogic Inc (Blazeup.ai) -->
    <article class="experience-item">
      <div class="job-header">
        <div class="job-title-company">
          <span class="role-title">Founding Software Engineer (AI &amp; Platform)</span> &mdash;
          <span class="company-name">Terralogic Inc (<a href="https://blazeup.ai" target="_blank" rel="noopener noreferrer">Blazeup.ai</a>)</span>
        </div>
        <div class="job-dates">Sep 2024 &ndash; Present</div>
      </div>
      <ul class="bullet-list">
        <li>Built Blazey, an enterprise multi-agent harness on LangGraph and FastAPI with reflection loops, dynamic agentic branching, and MongoDB vector memory, enforcing RBAC permissions across multi-step execution loops.</li>
        <li>Architected custom Model Context Protocol (MCP) servers and clients from scratch in Python and TypeScript, wrapping internal APIs and enterprise tools (ServiceNow, Jira, Salesforce) into secure, callable agent tools.</li>
        <li>Automated enterprise account provisioning and access governance across SaaS connectors by engineering SCIM-based identity sync workflows, enforcing OAuth 2.0 token validation for zero-trust compliance.</li>
        <li>Benchmarked agent workloads across cloud platforms, deploying FastAPI orchestrators on AWS EKS while routing inference to GCP GKE GPU pools, cutting compute costs by 22% compared to single-cloud baselines.</li>
        <li>Cut Time-to-First-Token (TTFT) by 65% across multi-turn agent tool hops by deploying open models on SGLang and vLLM with RadixAttention prefix caching on GPU pools, eliminating redundant tool-schema ingestion.</li>
        <li>Built an automated agent evaluation framework using LLM-as-a-judge benchmarks and golden scenario test suites, catching multi-step tool-misuse regressions to maintain 99.7% execution reliability.</li>
        <li>Hardened agent execution boundaries across 40+ microservices by architecting a dynamic spec reflector that exposes APIs as MCP tools, delegating user JWTs while confining autonomous tasks to sandboxed principals.</li>
        <li>Decoupled heavy analytics from transactional stores by streaming CDC change events into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop part fragmentation.</li>
        <li>Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries.</li>
        <li>Deployed an OpenTelemetry Collector daemonset across Kubernetes node pools to unify structured pod logs, trace IDs, and container metrics into AWS CloudWatch and GCP Cloud Monitoring, slashing MTTD on worker contention.</li>
        <li>Built a natural language analytics agent using SQLAlchemy and Pydantic converting user questions into optimized ClickHouse SQL, auto-provisioning Materialized Views to accelerate dashboard aggregations.</li>
        <li>Partnered directly with business leadership during live POC evaluations to identify operational friction, translating complex administrative workflows into agentic architectures that secured Blazeup's first enterprise contract.</li>
      </ul>
    </article>

    <!-- JerseySTEM -->
    <article class="experience-item">
      <div class="job-header">
        <div class="job-title-company">
          <span class="role-title">Software Engineer</span> &mdash;
          <span class="company-name">JerseySTEM</span>
        </div>
        <div class="job-dates">Feb 2024 &ndash; Sep 2024</div>
      </div>
      <ul class="bullet-list">
        <li>Cut administrative toil by 50% by building an automated backend workflow using Python and LangGraph, transforming unstructured email requests into validated schemas and automated tracking tasks.</li>
        <li>Engineered asynchronous webhook ingestion pipelines with Pydantic validation contracts and LangGraph workflows, automating request routing and task dispatch across internal team modules.</li>
        <li>Streamlined operations for 150+ organization members by building a responsive internal portal using TypeScript, Next.js, and Node.js, providing role-based data retrieval and task synchronization.</li>
      </ul>
    </article>

    <!-- Deloitte -->
    <article class="experience-item">
      <div class="job-header">
        <div class="job-title-company">
          <span class="role-title">Software Engineer</span> &mdash;
          <span class="company-name">Deloitte</span>
        </div>
        <div class="job-dates">Sep 2020 &ndash; Oct 2021</div>
      </div>
      <ul class="bullet-list">
        <li>Cut calculation runtimes by 2.5x by optimizing Azure Data Factory ETL pipelines and refactoring complex SQL stored procedures and aggregations across high-volume sales datasets.</li>
        <li>Automated enterprise ETL deployments by migrating legacy on-premise workloads to Azure Data Factory, establishing automated CI/CD pipelines via Azure DevOps to reduce deployment lead times.</li>
      </ul>
    </article>
  </section>

  <!-- ==================== TECHNICAL PROJECTS ==================== -->
  <section id="projects">
    <h2>Technical Projects</h2>
    <!-- Siayn -->
    <div class="experience-item">
      <div class="job-header">
        <div class="job-title-company">
          <span class="role-title">Siayn</span> &mdash;
          <span class="company-name">Autonomous Agent Runtime &amp; DAG Workflow Studio (<a href="https://github.com/AMX0013/Siayn" target="_blank" rel="noopener noreferrer">GitHub</a>)</span>
        </div>
        <div class="job-dates">Rust (Tokio, Axum), CDP, PostgreSQL (sqlx) &bull; 2026</div>
      </div>
      <ul class="bullet-list">
        <li>Architected a multithreaded DAG workflow orchestrator in Rust using Tokio, Axum, and sqlx (PostgreSQL), implementing topological sort, DFS cycle rejection, and heartbeat state recovery across concurrent worker threads.</li>
        <li>Eliminated slow autoregressive round-trips by engineering a sandboxed CDP browser runtime in Rust paired with a local System-1 scoring engine, evaluating DOM action candidates in single-digit milliseconds.</li>
      </ul>
    </div>
    <!-- Raft KV Store -->
    <div class="experience-item">
      <div class="job-header">
        <div class="job-title-company">
          <span class="role-title">Distributed Fault-Tolerant Key-Value Store</span> &mdash;
          <span class="company-name">Go, gRPC, Protobuf, Raft Consensus</span>
        </div>
        <div class="job-dates">2023</div>
      </div>
      <ul class="bullet-list">
        <li>Architected a distributed, fault-tolerant key-value store in Go implementing Raft consensus, leader election, log compaction, and gRPC routing pipelines to ensure linearizable consistency under network partitions.</li>
      </ul>
    </div>
  </section>

  <!-- ==================== EDUCATION ==================== -->
  <section id="education">
    <h2>Education</h2>
    <div class="education-item">
      <div class="education-header">
        <div>
          <span class="degree">Master of Science in Computer Science</span> &mdash;
          <span class="school">University at Buffalo, SUNY</span>
        </div>
        <div class="edu-dates">Graduated Feb 2024</div>
      </div>
      <div class="coursework">
        <strong>Relevant Coursework:</strong> Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
      </div>
    </div>
  </section>

</body>
</html>
'''

os.makedirs('Resumes/4/ust-ai-engineer', exist_ok=True)
with open('Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Created Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI.html successfully!")
