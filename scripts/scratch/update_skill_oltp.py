import os

files = [
    r'c:\Users\Amudh\OneDrive\Documents\Github\Resumes\.agent\skills\first-principles-resume\SKILL.md',
    r'c:\Users\Amudh\OneDrive\Documents\Github\Resumes\skills\first-principles-resume\SKILL.md'
]

old_row = """| ❌ *"Streamed enterprise telemetry into ClickHouse using Kafka and Flink, cutting latency by 4x."* | *"Writes are detrimental to an OLAP! Anyone can dump messages to ClickHouse. How did you prevent part exhaustion?"* | ✅ *"Engineered a high-throughput data ingestion pipeline using Debezium CDC, Kafka, and Apache Flink to stream telemetry into ClickHouse, buffering micro-batches to prevent small-part table fragmentation."* |"""

new_row = """| ❌ *"Streamed enterprise telemetry into ClickHouse using Kafka and Flink, cutting latency by 4x."* | *"It wasn't telemetry—it was CDC data mutations to recreate OLTP state in OLAP! And latency is NOT the brag since columnar OLAPs hate frequent writes. How did you protect ClickHouse while decoupling analytics?"* | ✅ *"Decoupled heavy analytics from transactional OLTP stores by streaming CDC data mutations into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop small-part fragmentation."* |"""

for fpath in files:
    with open(fpath, 'r', encoding='utf-8') as f:
        c = f.read()
    if old_row in c:
        c = c.replace(old_row, new_row, 1)
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(c)
        print(f"Updated {fpath}")
    else:
        print(f"Row not found in {fpath}")
