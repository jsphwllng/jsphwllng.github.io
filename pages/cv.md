---
permalink: /cv.html
layout: default
title: cv
description: "Joseph Welling's CV"
---
<a class="button" href="/cv.pdf" target="_blank" rel="noopener">Download this CV</a>

## Summary

Berlin-based Platform Engineer with 6 years of experience building secure cloud infrastructure on AWS and Kubernetes. Focused on harness engineering: the access, shared config, tool permissions and spend controls that let a whole company use AI coding agents safely. Known for delivering measurable cost savings and making technical concepts accessible to engineers through mentorship and internal training.

## Work Experience

**Senior Platform Engineer — Whereby**<br>
<span class="muted">Jun 2023 – Present</span>

- Built Whereby's Claude Code harness on AWS Bedrock, letting engineers use AI on customer-data workloads without onboarding a new subprocessor.
- Enforced agent guardrails in Terraform: a default-deny MCP allowlist tied to security review, an SCP-backed Bedrock budget kill switch, and CloudTrail usage reporting to spot runaway agent loops.
- Investigated and implemented AWS cost-saving measures achieving $57,567 in annual savings.
- Designed and implemented multi-region database architecture with disaster recovery and replication.
- Architected a testing strategy for blue/green EKS deployment pipelines and set up service, business-level and Lambda alerting across the platform.

**Platform Engineer — Scout24**<br>
<span class="muted">Dec 2021 – Jun 2023</span>

- Built systems for deploying applications within the Cloud Infrastructure team; developed custom Kubernetes controllers.
- Planned and executed a six-cluster Kubernetes upgrade with zero downtime.

**Backend Engineer — Alteos**<br>
<span class="muted">Jan 2021 – Dec 2021</span>

- Developed APIs and managed databases across authentication, finance-related services, and data processing using TypeScript and Golang on AWS/Kubernetes/PostgreSQL with solid CI/CD practices.

## Projects & Writing

- [Claude devbox](/blog/claude_devbox) — sandboxed EC2 harness for coding agents, away from laptop credentials.
- [Harness engineering Claude Code](/blog/claude_guardrails) — write-up on AI harness.

## Volunteering

**Python Instructor — ReDI School**<br>
<span class="muted">Sep 2024 – Present</span>

- Volunteer instructor for Python Fundamentals, Project Management, and Data Analytics tracks.
- Provide 1:1 student support, advising on career growth and technical skills including coordinating with industry professionals to conduct mock interviews for the students to get real world interview experience.

## Skills

- **Agent harness:** Claude Code, AWS Bedrock, MCP, hooks, permission policies, agent sandboxing
- **Languages:** TypeScript, Golang, Python, Bash
- **Cloud/Infra:** AWS, Terraform, Kubernetes, Helm, ArgoCD, Linux
- **Data/Workflow:** Dagster, PostgreSQL, Redis, DBT, Metabase
- **DevEx/CI:** GitHub Actions, Jenkins, build pipelines, artifact management
- **Observability:** Datadog, Prometheus, Grafana, Opensearch, SLOs, on-call
