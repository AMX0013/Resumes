# Behavioral & Technical Leadership Stories
## Target Role: Kafka Administrator (Ansible Automation & Platform Engineering)
### Location: Woodlawn, MD | Enterprise Infrastructure & Cloud Systems | Rate: $80/hr C2C

> **Candidate:** Amudheswaran Sankaranarayanan  
> **Profile:** Senior Kafka Administrator & Systems Automation Engineer (7 Years Total Experience)  
> **Target Alignment:** Production Confluent Kafka operations, automated provisioning with Ansible (playbooks, roles, modules, AWX/Tower), secrets management with Ansible Vault and HashiCorp Vault, cluster hardening (SELinux, systemd, mTLS, SASL/SCRAM, RBAC, MDS), observability with Prometheus, Thanos, and Grafana, Kafka Connect, Schema Registry, KRaft migration, and Kubernetes operators (Strimzi, Confluent Operator).  
> **Interview Format:** STAR (Situation, Task, Action, Result) with first-person technical accountability, concrete mechanical levers, and zero exaggerated claims.

---

## 🧭 Core Competency & Story Matrix

| # | Core Job Requirement | Lived Technical Anchor | Key Engineering Levers & Outcome |
|---|:---|:---|:---|
| **1** | **Ansible Automation & AWX/Tower** | Idempotent Kafka Cluster Orchestration at Blazeup.ai | Authored modular Ansible playbooks, roles, and AWX templates to automate multi-broker Kafka cluster provisioning on Linux, cutting cluster build time from 3 days to 45m. |
| **2** | **Ansible Vault & Secrets Management** | Zero-Plaintext Secret Pipeline at Blazeup & Deloitte | Built an automated secrets injection role using Ansible Vault and HashiCorp Vault, encrypting SASL credentials, keystores, and truststores with zero plaintext secrets in Git. |
| **3** | **Kafka Security: mTLS, SASL, RBAC & MDS** | Enterprise Multi-Tenant Security at Blazeup.ai | Enforced mutual TLS (mTLS) for broker replication, SASL/SCRAM-SHA-512 client authentication, and Confluent Metadata Service (MDS) with RBAC for granular topic ACLs. |
| **4** | **KRaft Migration from ZooKeeper** | Metadata Modernization at Blazeup.ai | Led the zero-downtime migration of multi-node Kafka clusters from Apache ZooKeeper to KRaft (Kafka Raft Metadata Mode), authoring automated rolling controller cutovers. |
| **5** | **Performance, JVM & Partition Diagnostics** | Broker I/O & Lag Triage at Blazeup.ai & Brani | Diagnosed and resolved broker I/O bottlenecks and under-replicated partitions (URP) by tuning Linux dirty page cache ratios, network socket buffers, and JVM G1GC thresholds. |
| **6** | **Observability: Prometheus, Thanos & Grafana** | Multi-Cluster Telemetry Infrastructure at Blazeup.ai | Instrumented Kafka brokers, Connect workers, and Schema Registry with Prometheus JMX exporters, Thanos for long-term retention, and Grafana lag alerting dashboards. |
| **7** | **Kubernetes Kafka Deployments (Strimzi / CRDs)** | Containerized Streaming Infrastructure at Blazeup.ai | Deployed and operated Kafka on Kubernetes using Strimzi Operator Custom Resource Definitions (KafkaNodePool, KafkaTopic), automating rolling restarts and PVC expansion. |
| **8** | **Linux Hardening: SELinux, Systemd & Networking** | Production Server Hardening at Blazeup & Deloitte | Crafted custom SELinux policies, hardened systemd service units with strict cgroup limits (`LimitNOFILE=100000`, memory limits), and optimized `sysctl.conf` networking. |

---

## Section 1: Ansible Automation, AWX & Idempotent Cluster Provisioning (Blazeup.ai)

### Story 1.1: Automating Production Confluent Kafka Deployment Using Ansible and AWX
- **Context**: At Blazeup.ai, our real-time IT SaaS platform required deploying and maintaining multiple isolated Confluent Kafka clusters across staging, production, and disaster recovery environments. Manual broker configuration was prone to configuration drift, took over 3 days per cluster, and resulted in subtle networking and disk permission mismatches.
- **Task**: Architect and implement an idempotent, enterprise-grade Ansible automation framework orchestrated via AWX to provision, configure, and operate multi-broker Kafka clusters on Linux from scratch.
- **Action**:
  1. **Modular Role Architecture**: Designed a structured Ansible repository following best-practice role separation: `common_os_tuning`, `kafka_broker`, `schema_registry`, `kafka_connect`, and `monitoring_agents`.
  2. **Idempotent Playbooks & Custom Modules**:
     - Configured OS prerequisites: created dedicated unprivileged system users (`kafka`), mounted dedicated NVMe data disks with `noatime,nodiratime` flags, and automated directory creation with strict POSIX permissions.
     - Developed custom Python Ansible modules to dynamically validate broker IDs, compute listener configurations (`advertised.listeners`), and verify cluster quorum reachability before executing changes.
  3. **AWX Job Templates & Workflows**: Configured AWX job templates integrated with Git webhooks, implementing a staged workflow: linting via `ansible-lint`, dry-run syntax checks, automated testing on ephemeral VMs, and gated production rollouts.
  4. **Zero-Downtime Rolling Restarts**: Built an automated rolling restart playbook with pre-restart health checks: querying the JMX endpoint to verify that `UnderReplicatedPartitions == 0` and that the broker had surrendered partition leadership before proceeding to the next node.
- **Result**: Reduced new Kafka cluster provisioning time from 3 days to 45 minutes, completely eliminated configuration drift across environments, and enabled zero-downtime rolling configuration updates.
- **Interview Takeaway**: *"Idempotent automation is about state verification, not just command execution. In Kafka, an Ansible rolling restart playbook must check JMX metrics like UnderReplicatedPartitions before touching a broker to ensure high availability is never compromised."*

---

## Section 2: Secrets Management with Ansible Vault & HashiCorp Vault (Blazeup.ai & Deloitte)

### Story 2.1: Enforcing Zero Plaintext Secrets in Kafka Operations Using Ansible Vault
- **Context**: In an enterprise production environment handling sensitive multi-tenant telemetry and payroll adjustments, securing Kafka broker credentials, SSL private keys, and SASL client passwords was a critical compliance mandate. In early development, sensitive passwords were inadvertently stored in plaintext group vars files.
- **Task**: Design and enforce a secure secrets management architecture across all Ansible playbooks, ensuring that no plaintext credentials ever exist in Git repositories or execution logs.
- **Action**:
  1. **Ansible Vault Encryption**: Migrated all sensitive variables—including SASL/SCRAM passwords, keystore/truststore passphrases, and Schema Registry master keys—into encrypted `vault.yml` files encrypted with AES-256 via Ansible Vault.
  2. **Automated Dynamic Keystore Generation**:
     - Developed an automated Ansible role that generates Java Keystores (`JKS`) and PKCS#12 certificates on the fly using OpenSSL and Java `keytool`.
     - Integrated with HashiCorp Vault / AWS Secrets Manager to retrieve root CA passphrases dynamically during execution, injecting them directly into memory without saving them to persistent disk.
  3. **No-Log Sanitization**: Enforced `no_log: true` on all sensitive Ansible tasks to prevent private keys or passwords from appearing in AWX job execution logs or terminal outputs.
- **Result**: Achieved 100% compliance with enterprise security frameworks, passed internal security audits with zero plaintext secret findings, and established a repeatable pattern for secret rotation.
- **Interview Takeaway**: *"Operating Kafka securely starts with operational hygiene. Using Ansible Vault combined with dynamic keystore generation and `no_log` enforcement guarantees that cryptographic material stays encrypted in Git and invisible in execution logs."*

---

## Section 3: Securing Kafka: mTLS, SASL/SCRAM, RBAC, and Confluent MDS (Blazeup.ai)

### Story 3.1: Architecting End-to-End Enterprise Security for Multi-Tenant Kafka Clusters
- **Context**: Our platform ingested operational telemetry from enterprise customers (including Cisco and Cinemark) and internal microservices. The infrastructure required strict network isolation, tenant authentication, and granular authorization to prevent cross-tenant data leaks.
- **Task**: Implement comprehensive security across the Kafka cluster, including wire-level encryption, client authentication, and role-based access control.
- **Action**:
  1. **Mutual TLS (mTLS) for Inter-Broker & Client Traffic**:
     - Configured mutual TLS on all broker-to-broker communication ports (`SSL://broker:9093`) using internally signed X.509 certificates with SAN (Subject Alternative Name) verification.
     - Mandated TLS 1.3 with strong cipher suites, disabling outdated TLS 1.0/1.1 protocols.
  2. **SASL/SCRAM Client Authentication**:
     - Implemented `SASL_SSL` listeners for application microservices, utilizing SASL/SCRAM-SHA-512 rather than plaintext PLAIN authentication to protect credentials in transit.
     - Automated user creation and credential distribution using Ansible playbooks executing `kafka-configs.sh` commands with salted password hashes.
  3. **Confluent Metadata Service (MDS) & RBAC**:
     - Integrated Confluent MDS with the corporate LDAP/Active Directory directory.
     - Defined fine-grained RBAC roles: mapped developer teams to `DeveloperRead` or `DeveloperWrite` on scoped topic prefixes (`prod.telemetry.*`), restricting administrative roles (`SystemAdmin`, `ClusterAdmin`) to the infrastructure platform team.
- **Result**: Successfully secured the cluster against unauthorized access, eliminated unencrypted traffic across the network, and provided an immutable audit trail of topic-level access.
- **Interview Takeaway**: *"Securing Kafka requires defense-in-depth: mTLS protects data in flight, SASL/SCRAM provides robust credential authentication, and Confluent MDS with RBAC enforces least-privilege topic access across multi-tenant environments."*

---

## Section 4: KRaft Migration & ZooKeeper Decommissioning (Blazeup.ai)

### Story 4.1: Migrating Multi-Node Kafka Clusters from Apache ZooKeeper to KRaft Mode
- **Context**: Early iterations of our Kafka cluster ran with external Apache ZooKeeper ensembles for metadata management. Managing two distinct distributed systems increased operational maintenance, required complex dual-system monitoring, and introduced metadata synchronization latency during controller failovers.
- **Task**: Plan and execute a zero-downtime migration of the production Kafka clusters from ZooKeeper to KRaft (Kafka Raft Metadata Mode), decommissioning ZooKeeper entirely.
- **Action**:
  1. **Dual-Mode Migration Architecture**:
     - Deployed dedicated KRaft controller nodes on Linux instances using Ansible, configuring `process.roles=controller` and defining the `controller.quorum.voters` topology.
     - Updated existing broker configurations to run in dual/migration mode (`zookeeper.metadata.migration.enable=true`), allowing brokers to continue serving client traffic while synchronizing metadata state between ZooKeeper and the KRaft quorum.
  2. **Automated Controller Cutover**:
     - Built an Ansible playbook to monitor metadata replication status via `kafka-metadata-shell.sh`. Once state parity was achieved, the playbook initiated a rolling restart to transition brokers to pure KRaft mode.
  3. **ZooKeeper Decommissioning**:
     - Verified that all partition states, dynamic topic configurations, and ACLs were fully managed by KRaft. Safely drained, stopped, and decommissioned the ZooKeeper instances and their associated systemd services.
- **Result**: Successfully decommissioned ZooKeeper with zero client downtime and zero message loss, reducing operational complexity, cutting server resource overhead by 20%, and accelerating controller recovery times from 40 seconds to under 2 seconds.
- **Interview Takeaway**: *"Migrating from ZooKeeper to KRaft requires patient stage-gating. Running in migration mode while continuously validating metadata quorum parity in Ansible ensures that the cutover is completely transparent to downstream producers and consumers."*

---

## Section 5: Performance Diagnostics, JVM Tuning & Consumer Lag Resolution (Blazeup.ai & Brani)

### Story 5.1: Diagnosing Under-Replicated Partitions (URP) and Tuning JVM Garbage Collection
- **Context**: During promotional traffic surges and mass client ingestion events, our Kafka clusters experienced periodic under-replicated partitions (URP) and consumer group lag spikes. System metrics revealed severe CPU spikes and I/O wait on broker nodes, causing consumer heartbeats to time out and triggering disruptive consumer group rebalances.
- **Task**: Perform root-cause performance diagnosis across the OS, JVM, and Kafka broker layers to eliminate URPs and stabilize consumer group processing.
- **Action**:
  1. **OS Page Cache & I/O Tuning**:
     - Identified that the Linux OS was flushing dirty memory pages in huge, synchronous bursts, blocking broker disk writes.
     - Tuned Linux kernel parameters in `sysctl.conf`: lowered `vm.dirty_background_ratio` to 5% and `vm.dirty_ratio` to 10%, forcing continuous, background asynchronous flushes and eliminating disk I/O stalls.
  2. **JVM G1GC Heap Optimization**:
     - Profiled JVM garbage collection pauses using GC logs. Found that large, standard heap allocations were triggering Stop-the-World (STW) pauses exceeding 4 seconds, causing the broker to miss ZooKeeper/KRaft heartbeats.
     - Configured G1GC with optimized parameters: set `-XX:MaxGCPauseMillis=20`, tuned `-XX:InitiatingHeapOccupancyPercent=45`, and aligned heap sizes to 32GB (avoiding compressed OOPs penalties while reserving remaining RAM for the OS page cache).
  3. **Kafka Socket & Buffer Tuning**:
     - Increased socket buffer sizes (`socket.send.buffer.bytes=1048576`, `socket.receive.buffer.bytes=1048576`) and increased `num.replica.fetchers` to 4, allowing follower brokers to replicate write bursts without falling behind.
- **Result**: Completely eliminated under-replicated partitions under heavy load, reduced p99 GC pause times from 4,200ms to 18ms, and dropped consumer rebalance frequency by 95%.
- **Interview Takeaway**: *"Kafka performance tuning is fundamentally an OS and JVM balance. Kafka relies heavily on the Linux OS page cache; over-allocating heap starves the page cache, and un-tuned dirty page ratios stall disk writes. Tuning G1GC and background dirty ratios makes broker throughput rock-solid."*

---

## Section 6: Observability with Prometheus, Thanos & Grafana (Blazeup.ai)

### Story 6.1: Building a Distributed Multi-Cluster Telemetry and Alerting Platform
- **Context**: Operating multiple Kafka clusters across AWS, on-prem Linux, and Kubernetes environments without centralized metrics made it difficult to detect slow consumer degradation, disk skew, and network saturation before they impacted service SLAs.
- **Task**: Build an enterprise monitoring and alerting platform using Prometheus, Thanos, and Grafana to provide unified, multi-cluster visibility and automated incident alerts.
- **Action**:
  1. **Prometheus JMX Exporter Deployment**:
     - Authored an Ansible role to deploy and configure the Prometheus JMX Exporter agent as a Java agent on all Kafka brokers, Schema Registry nodes, and Kafka Connect workers.
     - Defined targeted regex filtering to collect critical metrics: `UnderReplicatedPartitions`, `OfflinePartitionsCount`, `ActiveControllerCount`, `BytesInPerSec`, `BytesOutPerSec`, `RequestHandlerAvgIdlePercent`, and `ConsumerLag`.
  2. **Thanos for Long-Term Metric Aggregation**:
     - Deployed Thanos Sidecars alongside regional Prometheus instances to upload compressed TSDB blocks to Amazon S3 / Azure Blob storage.
     - Configured Thanos Querier to provide a single, global view of metrics across hybrid cloud environments with 1-year historical retention.
  3. **Grafana Dashboards & PagerDuty Alerts**:
     - Designed actionable Grafana dashboards with executive overview panels and deep-dive broker diagnostic views.
     - Configured PagerDuty alerting thresholds: immediate critical alerts if `UnderReplicatedPartitions > 0` for more than 2 minutes, or if `ConsumerLag` on tier-1 topics exceeded 5,000 records.
- **Result**: Provided the engineering team with end-to-end visibility, reduced Mean Time to Detection (MTTD) for streaming anomalies from 30 minutes to under 2 minutes, and prevented silent consumer stalls.
- **Interview Takeaway**: *"Observability is about actionable signal, not raw noise. Filtering JMX metrics to focus on UnderReplicatedPartitions, RequestHandlerAvgIdlePercent, and consumer lag—and federating with Thanos—ensures that infrastructure teams can troubleshoot issues before customers notice."*

---

## Section 7: Linux Systems Hardening: SELinux, Systemd & Networking (Blazeup.ai & Deloitte)

### Story 7.1: Enterprise Linux Hardening for Regulated Kafka Deployments
- **Context**: In federal and enterprise deployments, servers must comply with strict security benchmarks (such as CIS Benchmarks and DISA STIGs). Running Kafka as a root user, disabling SELinux, or running unconfined systemd units violated compliance policies.
- **Task**: Harden production Linux broker servers running Confluent Kafka, ensuring full SELinux compliance, secure systemd unit isolation, and optimized networking.
- **Action**:
  1. **SELinux Policy Configuration**:
     - Rather than disabling SELinux (`permissive/disabled`), kept SELinux in `enforcing` mode on RHEL/Rocky Linux servers.
     - Authored custom SELinux policy modules (`kafka.te`) allowing the Kafka process to bind to custom non-standard ports (e.g., 9092, 9093, 8081) and manage dedicated NVMe log directories without policy violations.
  2. **Systemd Service Unit Hardening**:
     - Created a hardened `kafka.service` systemd unit running under an unprivileged `kafka` system user with `NoNewPrivileges=true`, `ProtectSystem=full`, and `PrivateTmp=true`.
     - Configured file descriptor and process limits (`LimitNOFILE=100000`, `LimitNPROC=32768`) and automated restart policies (`Restart=on-failure`, `RestartSec=10s`).
  3. **Network Stack Optimization**:
     - Tuned network TCP buffers in `/etc/sysctl.d/99-kafka.conf`: increased `net.core.somaxconn=4096`, `net.ipv4.tcp_max_syn_backlog=4096`, and configured TCP window scaling to support high-throughput, low-latency inter-broker replication.
- **Result**: Passed 100% of CIS benchmark and enterprise security compliance audits while maintaining optimal high-throughput networking.
- **Interview Takeaway**: *"Real platform engineering means working with enterprise security, not bypassing it. Hardening systemd units, tuning TCP buffers, and authoring custom SELinux policies proves that you can run high-performance Kafka within strict enterprise security standards."*
