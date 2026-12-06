import os
from playwright.sync_api import sync_playwright
from pypdf import PdfReader

html_tuned = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Amudheswaran Sankaranarayanan - AI Engineer Resume</title>
  <style>
    /* ==========================================================================
       ATS-Optimized & Single-Page Master Stylesheet
       - Perfectly proportioned for single-page Letter format
       - Generous, highly legible typography (8.5pt Arial, 1.26 line-height)
       - Crisp visual hierarchy, balanced section margins
       - Zero fluff, 100% mechanical systems depth
       ========================================================================== */

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: Arial, "Helvetica Neue", Helvetica, sans-serif;
      font-size: 8.4pt;
      line-height: 1.25;
      color: #111827;
      background-color: #ffffff;
      padding: 18px 24px;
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
      font-size: 15.5pt;
      font-weight: 700;
      letter-spacing: 0.4px;
      color: #111827;
      text-transform: uppercase;
      margin-bottom: 1.5px;
    }

    .title-subheading {
      font-size: 8.8pt;
      font-weight: 600;
      color: #374151;
      margin-bottom: 2.5px;
    }

    .contact-info {
      font-size: 8.1pt;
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
      margin-bottom: 4.5px;
    }

    h2 {
      font-size: 9.2pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: #111827;
      border-bottom: 1px solid #9ca3af;
      padding-bottom: 1px;
      margin-bottom: 2.5px;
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
      gap: 1.6px;
    }

    .skills-item {
      font-size: 8.1pt;
      color: #1f2937;
      line-height: 1.21;
    }

    .skills-item strong {
      color: #111827;
    }

    /* Experience Items */
    .experience-item {
      margin-bottom: 3.5px;
    }

    .job-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 1px;
    }

    .job-title-company {
      font-size: 8.8pt;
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
      margin-bottom: 1.4px;
      line-height: 1.22;
      color: #1f2937;
      text-align: left;
    }

    /* Education */
    .education-item {
      margin-bottom: 1px;
    }

    .education-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }

    .degree {
      font-size: 8.6pt;
      font-weight: 700;
      color: #111827;
    }

    .school {
      font-size: 8.6pt;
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
      margin-top: 0.5px;
      font-size: 7.9pt;
      color: #374151;
      line-height: 1.18;
    }

    .coursework strong {
      color: #111827;
    }

    /* Print Optimization */
    @media print {
      body {
        padding: 0;
        max-width: 100%;
        font-size: 8.2pt;
        line-height: 1.21;
      }

      .header {
        margin-bottom: 3px;
        padding-bottom: 1.5px;
      }

      h1 {
        font-size: 14.5pt;
      }

      h2 {
        font-size: 8.8pt;
        margin-bottom: 2px;
        padding-bottom: 0.8px;
      }

      section {
        margin-bottom: 3.5px;
      }

      .summary-text {
        font-size: 8.0pt;
        line-height: 1.20;
      }

      .skills-item {
        font-size: 7.9pt;
        line-height: 1.18;
      }

      .experience-item {
        margin-bottom: 2.5px;
      }

      ul.bullet-list {
        padding-left: 13px;
      }

      ul.bullet-list li {
        font-size: 7.9pt;
        margin-bottom: 1.1px;
        line-height: 1.19;
      }

      .degree, .school {
        font-size: 8.3pt;
      }

      .coursework {
        font-size: 7.6pt;
        line-height: 1.16;
      }

      @page {
        size: letter;
        margin: 0.20in 0.26in 0.18in 0.26in;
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
        <li>Hardened agent execution boundaries across core microservices by architecting a dynamic spec reflector that exposes APIs as MCP tools, delegating user JWTs while confining autonomous tasks to sandboxed principals.</li>
        <li>Decoupled heavy analytics from transactional stores by streaming CDC change events into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop part fragmentation.</li>
        <li>Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries.</li>
        <li>Built a natural language analytics agent using SQLAlchemy and Pydantic converting user questions into optimized ClickHouse SQL, auto-provisioning Materialized Views to accelerate dashboard aggregations.</li>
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

output_html = 'Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI_1Page.html'
output_pdf = 'Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI_1Page.pdf'
output_screenshot = 'Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI_1Page_Visual.png'

with open(output_html, 'w', encoding='utf-8') as f:
    f.write(html_tuned)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    # Check screen rendering at standard US Letter 816 x 1056 px
    page = browser.new_page(viewport={'width': 816, 'height': 1056})
    page.goto('file:///' + os.path.abspath(output_html).replace('\\\\', '/'), wait_until='networkidle')
    page.wait_for_timeout(1000)
    
    # Save high-res screenshot
    page.screenshot(path=output_screenshot, full_page=True)
    
    # Compile to PDF
    page.pdf(
        path=output_pdf,
        format='Letter',
        print_background=True,
        margin={'top': '0.20in', 'right': '0.26in', 'bottom': '0.18in', 'left': '0.26in'}
    )
    browser.close()

reader = PdfReader(output_pdf)
print(f"Generated {output_pdf} successfully with EXACTLY {len(reader.pages)} page(s)!")
print(f"Saved visual screenshot to {output_screenshot}")
