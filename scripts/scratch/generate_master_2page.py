html_2page = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Amudheswaran Sankaranarayanan - AI Engineer Resume</title>
  <style>
    /* ==========================================================================
       ATS-Optimized & 2-Page Print-Ready Stylesheet
       - Generous, comfortable typography (9pt Arial, 1.30 line-height)
       - Standard print margins (0.35in top/bottom, 0.40in sides)
       - Deterministic single-column layout for ATS parser accuracy
       - Semantic HTML5 structure (Header, Section, Article)
       - Native list bullets (no CSS pseudo-elements or Unicode glyph hacks)
       ========================================================================== */

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: Arial, "Helvetica Neue", Helvetica, sans-serif;
      font-size: 9pt;
      line-height: 1.32;
      color: #111827;
      background-color: #ffffff;
      padding: 22px 30px;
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
      border-bottom: 1.5px solid #111827;
      padding-bottom: 5px;
      margin-bottom: 8px;
      text-align: center;
    }

    h1 {
      font-size: 18.5pt;
      font-weight: 700;
      letter-spacing: 0.5px;
      color: #111827;
      text-transform: uppercase;
      margin-bottom: 2px;
    }

    .title-subheading {
      font-size: 9.4pt;
      font-weight: 600;
      color: #374151;
      margin-bottom: 4px;
    }

    .contact-info {
      font-size: 8.6pt;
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
      margin-bottom: 8px;
    }

    h2 {
      font-size: 10.2pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      color: #111827;
      border-bottom: 1.2px solid #9ca3af;
      padding-bottom: 2px;
      margin-bottom: 4px;
    }

    .summary-text {
      font-size: 8.8pt;
      color: #1f2937;
      line-height: 1.33;
      text-align: justify;
    }

    /* Skills Block */
    .skills-block {
      display: flex;
      flex-direction: column;
      gap: 2.5px;
    }

    .skills-item {
      font-size: 8.6pt;
      color: #1f2937;
      line-height: 1.28;
    }

    .skills-item strong {
      color: #111827;
    }

    /* Experience Items */
    .experience-item {
      margin-bottom: 7px;
      page-break-inside: avoid;
    }

    .job-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 1px;
    }

    .job-title-company {
      font-size: 9.3pt;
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
      font-size: 8.8pt;
      font-weight: 600;
      color: #374151;
      text-align: right;
      white-space: nowrap;
    }

    /* Bullet Lists */
    ul.bullet-list {
      list-style-type: disc;
      padding-left: 17px;
      margin-top: 1px;
    }

    ul.bullet-list li {
      margin-bottom: 2.5px;
      line-height: 1.30;
      color: #1f2937;
      text-align: left;
    }

    /* Education */
    .education-item {
      margin-bottom: 3px;
      page-break-inside: avoid;
    }

    .education-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }

    .degree {
      font-size: 9.3pt;
      font-weight: 700;
      color: #111827;
    }

    .school {
      font-size: 9.3pt;
      font-weight: 600;
      color: #374151;
    }

    .edu-dates {
      font-size: 8.8pt;
      font-weight: 600;
      color: #374151;
      text-align: right;
      white-space: nowrap;
    }

    .coursework {
      margin-top: 2px;
      font-size: 8.4pt;
      color: #374151;
      line-height: 1.28;
    }

    .coursework strong {
      color: #111827;
    }

    /* Print Optimization */
    @media print {
      body {
        padding: 0;
        max-width: 100%;
        font-size: 9pt;
        line-height: 1.30;
      }

      .header {
        margin-bottom: 6px;
        padding-bottom: 3px;
      }

      h1 {
        font-size: 17.5pt;
      }

      h2 {
        font-size: 10pt;
        margin-bottom: 3px;
      }

      section {
        margin-bottom: 7px;
      }

      .summary-text {
        font-size: 8.7pt;
        line-height: 1.28;
      }

      .skills-item {
        font-size: 8.5pt;
        line-height: 1.25;
      }

      .experience-item {
        margin-bottom: 6px;
        page-break-inside: avoid;
      }

      ul.bullet-list {
        padding-left: 16px;
      }

      ul.bullet-list li {
        font-size: 8.7pt;
        margin-bottom: 2px;
        line-height: 1.28;
      }

      .education-item {
        margin-bottom: 2px;
      }

      .degree, .school {
        font-size: 9pt;
      }

      .coursework {
        font-size: 8.2pt;
        line-height: 1.25;
      }

      @page {
        size: letter;
        margin: 0.35in 0.40in;
      }
    }
  </style>
</head>
<body>

  <!-- ==================== HEADER / CONTACT INFO ==================== -->
  <div class="header">
    <h1>Amudheswaran Sankaranarayanan</h1>
    <div class="title-subheading">
      AI Engineer &bull; Agentic Workflows, MCP Integration &amp; Distributed Systems &bull; UB Alum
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
      AI Engineer with 4 years of experience architecting autonomous agent harnesses, Model Context Protocol (MCP) integrations, and high-throughput event-driven systems across cloud environments (AWS &amp; GCP). Shipped production multi-agent workflows using LangGraph, Python (FastAPI), and NestJS, implementing custom MCP servers, connector APIs (REST, OAuth 2.0), SCIM identity provisioning, and GKE GPU prompt prefix caching. Deep background in distributed data pipelines, synchronizing OLTP state to ClickHouse OLAP via Kafka and Flink with zero small-part fragmentation.
    </p>
  </section>

  <!-- ==================== TECHNICAL SKILLS ==================== -->
  <section id="skills">
    <h2>Technical Skills</h2>
    <div class="skills-block">
      <div class="skills-item">
        <strong>Agentic AI &amp; Orchestration:</strong> LangGraph, LangChain, Multi-Agent Workflows, DAG Scheduling, Reflection Loops, Tool-Calling, Token Budgeting, Structured Outputs (Pydantic), Vector Memory
      </div>
      <div class="skills-item">
        <strong>MCP &amp; Systems Integration:</strong> Model Context Protocol (MCP Servers &amp; Clients), SCIM Identity Provisioning, REST APIs, OAuth 2.0, Webhook Event Listeners, SaaS Connectors (ServiceNow, Jira, Salesforce, Stripe)
      </div>
      <div class="skills-item">
        <strong>Languages &amp; Frameworks:</strong> Python (FastAPI, Pydantic, SQLAlchemy), TypeScript, Node.js, NestJS, SQL, Rust (Tokio, Axum), Go, Java (Spring Boot)
      </div>
      <div class="skills-item">
        <strong>Distributed Systems &amp; Cloud:</strong> Apache Kafka, Apache Flink, Debezium CDC, ClickHouse, Redis, MongoDB, Kubernetes (GKE &amp; EKS), AWS (SQS, CloudWatch, IAM), GCP, Docker, OpenTelemetry, Azure Data Factory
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
        <li>Built Blazey, an enterprise multi-agent harness on LangGraph and FastAPI with reflection loops, dynamic agentic branching, token budgeting, and multi-tenant MongoDB vector memory, enforcing RBAC permissions across multi-step execution loops.</li>
        <li>Architected custom Model Context Protocol (MCP) servers and clients from scratch in Python and TypeScript, wrapping internal APIs and enterprise tools (ServiceNow, Jira, Salesforce) into secure, callable agent tools.</li>
        <li>Automated enterprise account provisioning and access governance across SaaS connectors by engineering SCIM-based identity sync workflows, enforcing OAuth 2.0 token validation for zero-trust compliance.</li>
        <li>Benchmarked agent serving workloads across AWS and GCP GPU pools to profile spot pricing volatility, TTFT, and token throughput under burst load, establishing cost-optimal model provisioning and multi-cloud failover policies.</li>
        <li>Cut Time-to-First-Token (TTFT) by 65% across multi-turn agent tool hops by deploying open models on SGLang and vLLM with RadixAttention prefix caching on GPU pools, eliminating redundant tool-schema ingestion.</li>
        <li>Built an automated agent evaluation framework using LLM-as-a-judge benchmarks and golden scenario test suites, catching multi-step tool-misuse regressions and schema drift across release cycles.</li>
        <li>Hardened agent execution boundaries across core microservices by architecting a dynamic spec reflector that exposes APIs as MCP tools, delegating user JWTs while confining autonomous tasks to sandboxed principals.</li>
        <li>Decoupled heavy analytics from transactional stores by streaming CDC change events into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop part fragmentation.</li>
        <li>Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries.</li>
        <li>Deployed an OpenTelemetry Collector daemonset across Kubernetes node pools to unify structured pod logs, trace IDs, and container metrics into CloudWatch and GCP Cloud Monitoring, slashing MTTD on worker contention.</li>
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
        <li>Cut administrative triage time by 50% by building a LangGraph automation pipeline in Python, parsing inbound emails and meeting transcripts into structured action items and auto-generating validated tracking tickets in Jira.</li>
        <li>Engineered asynchronous webhook ingestion pipelines with Pydantic validation contracts and LangGraph workflows, automating request routing and task dispatch across internal team modules.</li>
        <li>Built an internal volunteer management portal using TypeScript, Node.js, and Next.js to administer an organization roster of 150+ members, delivering role-based member profiles and personalized Jira task synchronization.</li>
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
        <li>Accelerated sales compensation calculations 2.5x by refactoring complex SQL stored procedures and multi-stage aggregations on Azure Data Factory, establishing automated CI/CD release pipelines via Azure DevOps.</li>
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
        <div class="job-dates">Rust (Tokio, Axum), PostgreSQL &bull; 2026</div>
      </div>
      <ul class="bullet-list">
        <li>Architected a multithreaded DAG workflow orchestrator in Rust using Tokio, Axum, and sqlx, implementing topological sorting, DFS cycle rejection, and persistent worker heartbeats to recover stalled execution states.</li>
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
        <li>Architected a distributed key-value store in Go implementing the Raft consensus algorithm, leader election, log compaction, and snapshot recovery via gRPC to guarantee linearizable consistency under network partitions.</li>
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

path = 'Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI.html'
with open(path, 'w', encoding='utf-8') as f:
    f.write(html_2page)

print(f"Updated {path} successfully!")
