#!/usr/bin/env python3
import re, html, json, time
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Any, Optional, Tuple

# Parse resume
def parse_resume(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract name
    name_match = re.search(r'<h1>([^<]+)</h1>', content)
    name = name_match.group(1) if name_match else "Candidate"
    
    # Extract summary
    summary_match = re.search(r'<p class="summary-text">(.*?)</p>', content, re.DOTALL)
    summary = (summary_match.group(1) if summary_match else "").strip()
    
    # Extract skills
    skills_section = re.search(r'<section id="skills">.*?</section>', content, re.DOTALL)
    skills_text = ""
    if skills_section:
        skills_text = re.sub(r'<[^>]+>', ' ', skills_section.group(0)).strip()
    
    # Extract education
    edu_section = re.search(r'<section id="education">.*?</section>', content, re.DOTALL)
    edu_text = ""
    if edu_section:
        edu_text = re.sub(r'<[^>]+>', ' ', edu_section.group(0)).strip()
    
    # Extract bullets with company info
    bullets = []
    current_company = ""
    current_role = ""
    
    for match in re.finditer(r'<span class="role-title">([^<]+)</span>\s*—\s*<span class="company-name">([^<]+)</span>', content):
        current_role = match.group(1).strip()
        current_company = re.sub(r'<[^>]+>', '', match.group(2)).strip()
    
    # Extract all li bullets
    for li_match in re.finditer(r'<li>(.*?)</li>', content, re.DOTALL):
        bullet_text = re.sub(r'<[^>]+>', '', html.unescape(li_match.group(1))).strip()
        bullet_text = ' '.join(bullet_text.split())
        bullets.append({
            'text': bullet_text,
            'company': current_company,
            'role': current_role
        })
    
    return name, summary, skills_text, edu_text, bullets

# Core keywords for Apple Compute Networking role
APPLE_KEYS = [
    "go", "golang", "python", "java", "sdn", "overlay networking", "vxlan", "bgp", "dpdk", "ovs", "fd.io", "frr",
    "kubernetes", "grpc", "rest api", "distributed systems", "concurrency", "parallelism",
    "aws", "gcp", "cloudstack", "openstack", "cloud"
]

# Read files
resume_path = "C:/Users/Amudh/OneDrive/Documents/Github/Resumes/Resumes/4/apple/AmudheswaranResume26-ComputeNetworking.html"
jd_path = "C:/Users/Amudh/OneDrive/Documents/Github/Resumes/Resumes/4/apple/software-engineer-compute-networking_jd.txt"

name, summary, skills, edu, bullets = parse_resume(resume_path)

with open(jd_path, 'r', encoding='utf-8') as f:
    jd_text = f.read()

# Join all content for keyword matching
all_content = (summary + " " + skills + " " + edu + " " + " ".join(b['text'] for b in bullets)).lower()

print("=" * 80)
print("APPLE COMPUTE NETWORKING RESUME EVALUATION")
print("=" * 80)
print()
print("Candidate:", name)
print("File:", resume_path)
print()

# Check key requirements
print("KEY REQUIREMENTS CHECK:")
print("-" * 40)

# Education
has_ms_cs = bool(re.search(r'master|ms|m\.s\..*computer science|c\s+computer science', edu + summary, re.I))
print("  MS in Computer Science:", "PASS" if has_ms_cs else "FAIL")

# 2+ years experience
has_exp = bool(re.search(r'\d|\d\s+years|20\d{2}', summary + edu, re.I))
print("  2+ years experience:", "PASS" if has_exp else "FAIL")

# Go fluency
has_go = bool(re.search(r'\bgo\b|golang', all_content, re.I))
print("  Go fluency:", "PASS" if has_go else "FAIL")

# SDN/Overlay networking
has_sdn = bool(re.search(r'sdn|overlay.?network|vxlan|bgp', all_content, re.I))
print("  SDN/Overlay networking:", "PASS" if has_sdn else "FAIL")

# gRPC/REST APIs
has_api = bool(re.search(r'grpc|rest.?api|api.*interface', all_content, re.I))
print("  gRPC/REST APIs:", "PASS" if has_api else "FAIL")

# Distributed systems
has_dist = bool(re.search(r'distributed.?system|distributed.?lock|microservice', all_content, re.I))
print("  Distributed systems:", "PASS" if has_dist else "FAIL")

# Concurrency/Parallelism
has_conc = bool(re.search(r'concurrency|parallelism', all_content, re.I))
print("  Concurrency/Parallelism:", "PASS" if has_conc else "FAIL")

# Communication
has_comm = bool(re.search(r'collaborat|communicat|review|mentor|lead', all_content, re.I))
print("  Communication skills:", "PASS" if has_comm else "FAIL")

# Check preferred qualifications
print()
print("PREFERRED QUALIFICATIONS CHECK:")
print("-" * 40)
has_dpdk = bool(re.search(r'dpdk|ovs|fd\.io|frr', all_content, re.I))
print("  DPDK/OVS/FD.io/FRR:", "PASS" if has_dpdk else "Note (nice to have)")

has_cloud_tech = bool(re.search(r'aws|gcp|cloudstack|openstack', all_content, re.I))
print("  Cloud tech (AWS/GCP/etc):", "PASS" if has_cloud_tech else "Note (nice to have)")

has_java = bool(re.search(r'\bjava\b', all_content, re.I))
print("  Java:", "PASS" if has_java else "Note (nice to have)")

has_cpp = bool(re.search(r'\bc\+\+|c/c\+\+', all_content, re.I))
print("  C/C++:", "PASS" if has_cpp else "Note (nice to have)")

# Bullet quality check
print()
print("BULLET QUALITY AUDIT:")
print("-" * 40)
print("Total bullets:", len(bullets))
print("Bullet count:", len(bullets), "(should be 10-20)")

# Check for action verbs and results
action_verbs = ['engineered', 'designed', 'built', 'implemented', 'deployed', 'optimized', 'architected', 'stopped', 'eliminated', 'tuned', 'led', 'mentored']
result_words = ['eliminating', 'eliminated', 'reducing', 'stabilizing', 'ensuring', 'preventing', 'creating', 'blocking', 'enforcing', 'hardening']

good_bullets = 0
for i, b in enumerate(bullets, 1):
    text = b['text'].lower()
    has_action = any(v in text for v in action_verbs)
    has_result = any(r in text for r in result_words)
    if has_action and has_result:
        good_bullets += 1
        print("  [" + str(i) + "] CHEESEBURGER -", b['company'][:30] + "...")
    else:
        print("  [" + str(i) + "] Needs improvement -", b['company'][:30] + "...")

print()
print("Good quality bullets:", good_bullets, "/", len(bullets))
print("=" * 80)