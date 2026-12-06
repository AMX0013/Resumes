html_1page = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Amudheswaran Sankaranarayanan - AI Engineer Resume</title>
  <style>
    /* ==========================================================================
       ATS-Optimized & Single-Page Print-Ready Stylesheet
       - Strict single-page budget: 10 bullets, compact vertical rhythm
       - Standard web-safe typography (Arial / Helvetica)
       - Semantic HTML5 structure with body-level contact info for parser reliability
       - Native list bullets (no CSS pseudo-elements or Unicode glyph hacks)
       ========================================================================== */

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: Arial, "Helvetica Neue", Helvetica, sans-serif;
      font-size: 8.5pt;
      line-height: 1.25;
      color: #111827;
      background-color: #ffffff;
      padding: 16px 24px;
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
      border-bottom: 1.3px solid #111827;
      padding-bottom: 3px;
      margin-bottom: 5px;
      text-align: center;
    }

    h1 {
      font-size: 16pt;
      font-weight: 700;
      letter-spacing: 0.5px;
      color: #111827;
      text-transform: uppercase;
      margin-bottom: 2px;
    }

    .title-subheading {
      font-size: 8.9pt;
      font-weight: 600;
      color: #374151;
      margin-bottom: 2px;
    }

    .contact-info {
      font-size: 8.2pt;
      color: #4b5563;
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 6px;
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
      margin-bottom: 4.5px;
    }

    h2 {
      font-size: 9.3pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: #111827;
      border-bottom: 1px solid #9ca3af;
      padding-bottom: 1px;
      margin-bottom: 3px;
    }

    .summary-text {
      font-size: 8.2pt;
      color: #1f2937;
      line-height: 1.24;
      text-align: justify;
    }

    /* Skills Block */
    .skills-block {
      display: flex;
      flex-direction: column;
      gap: 1.4px;
    }

    .skills-item {
      font-size: 8.1pt;
      color: #1f2937;
      line-height: 1.22;
    }

    .skills-item strong {
      color: #111827;
    }

    /* Experience Items */
    .experience-item {
      margin-bottom: 3.5px;
      page-break-inside: avoid;
    }

    .job-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 1px;
    }

    .job-title-company {
      font-size: 8.7pt;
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
      font-size: 8.2pt;
      font-weight: 600;
      color: #374151;
      text-align: right;
      white-space: nowrap;
    }

    /* Bullet Lists */
    ul.bullet-list {
      list-style-type: disc;
      padding-left: 14px;
      margin-top: 1px;
    }

    ul.bullet-list li {
      margin-bottom: 1.5px;
      line-height: 1.22;
      color: #1f2937;
      text-align: left;
    }

    /* Education */
    .education-item {
      margin-bottom: 1px;
      page-break-inside: avoid;
    }

    .education-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }

    .degree {
      font-size: 8.7pt;
      font-weight: 700;
      color: #111827;
    }

    .school {
      font-size: 8.7pt;
      font-weight: 600;
      color: #374151;
    }

    .edu-dates {
      font-size: 8.2pt;
      font-weight: 600;
      color: #374151;
      text-align: right;
      white-space: nowrap;
    }

    .coursework {
      margin-top: 1px;
      font-size: 7.9pt;
      color: #374151;
      line-height: 1.20;
    }

    .coursework strong {
      color: #111827;
    }

    /* Print Optimization */
    @media print {
      body {
        padding: 0;
        max-width: 100%;
        font-size: 8.4pt;
        line-height: 1.22;
      }

      .header {
        margin-bottom: 3.5px;
        padding-bottom: 1.5px;
      }

      h1 {
        font-size: 15pt;
      }

      h2 {
        font-size: 9pt;
        margin-bottom: 2px;
      }

      section {
        margin-bottom: 3.5px;
      }

      .summary-text {
        font-size: 8.1pt;
        line-height: 1.21;
      }

      .skills-item {
        font-size: 7.9pt;
        line-height: 1.18;
      }

      .experience-item {
        margin-bottom: 3px;
        page-break-inside: avoid;
      }

      ul.bullet-list {
        padding-left: 13px;
      }

      ul.bullet-list li {
        font-size: 7.9pt;
        margin-bottom: 1.2px;
        line-height: 1.20;
      }

      .education-item {
        margin-bottom: 0.5px;
      }

      .degree, .school {
        font-size: 8.4pt;
      }

      .coursework {
        font-size: 7.7pt;
        line-height: 1.18;
      }

      @page {
        size: letter;
        margin: 0.22in 0.30in 0.20in 0.30in;
      }
    }
  </style>
</head>
<body>

  <!-- ==================== HEADER / CONTACT INFO ==================== -->
  <div class="header">
    <h1>Amudheswaran Sankaranarayanan</h1>
    <div class="title-subheading">
      AI Engineer &bull; Agentic Workflows, MCP Integration &amp; Distributed Systems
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
      AI Engineer with 4 years of experience architecting autonomous agent harnesses, Model Context Protocol (MCP) integrations, and high-throughput event-driven systems. Built production multi-agent workflows using LangGraph, Python (FastAPI), and NestJS, implementing custom MCP servers, connector APIs (REST, OAuth 2.0), and GKE GPU prompt prefix caching. Deep background in distributed data pipelines, synchronizing OLTP state to ClickHouse OLAP via Kafka and Flink with zero small-part fragmentation.
    </p>
  </section>

  <!-- ==================== TECHNICAL SKILLS ==================== -->
  <section id="skills">
    <h2>Technical Skills</h2>
    <div class="skills-block">
      <div class="skills-item">
        <strong>Agentic AI &amp; Orchestration:</strong> LangGraph, Multi-Agent Workflows, DAG Scheduling, Reflection Loops, Tool-Calling, Token Budgeting, Structured Outputs (Pydantic), Vector Memory
      </div>
      <div class="skills-item">
        <strong>MCP &amp; Systems Integration:</strong> Model Context Protocol (MCP Servers &amp; Clients), REST APIs, OAuth 2.0, Webhook Event Listeners, SaaS Connectors (ServiceNow, Jira, Salesforce, Stripe)
      </div>
      <div class="skills-item">
        <strong>Languages &amp; Frameworks:</strong> Python (FastAPI, Pydantic, SQLAlchemy), TypeScript, Node.js, NestJS, SQL, Rust (Tokio, Axum), Go, Java
      </div>
      <div class="skills-item">
        <strong>Distributed Systems &amp; Cloud:</strong> Apache Kafka, Apache Flink, Debezium CDC, ClickHouse, Redis, MongoDB, Kubernetes (GKE), Docker, OpenTelemetry, Azure Data Factory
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
        <li>Built Blazey, a multi-step agent harness using LangGraph and FastAPI with reflection loops, dynamic agentic branching, token budgeting, and multi-tenant MongoDB vector memory, enforcing RBAC permission checks on every autonomous tool invocation.</li>
        <li>Architected custom Model Context Protocol (MCP) servers and clients in Python and TypeScript across a modular monolith connector suite (ServiceNow, Jira, Salesforce), exposing business APIs as callable tools with asynchronous webhook event listeners.</li>
        <li>Cut inference latency by 65% across agent developer tooling by deploying prompt prefix caching on GKE GPU node pools, reusing computed KV cache states across recurring tool-schema definitions to accelerate multi-turn execution.</li>
        <li>Decoupled heavy reporting queries from transactional MongoDB stores by streaming CDC events into ClickHouse via Debezium and Kafka, tuning Apache Flink batch sinks to aggregate micro-writes into wide columnar blocks and prevent small-part table fragmentation.</li>
        <li>Prevented race conditions on concurrent balance mutations by implementing distributed Redis locks with optimistic versioning, authoring an idempotent Stripe transaction ledger with webhook replay protection to guarantee financial consistency under retries.</li>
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

path = 'Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI_1Page.html'
with open(path, 'w', encoding='utf-8') as f:
    f.write(html_1page)

print(f"Created {path} successfully!")
