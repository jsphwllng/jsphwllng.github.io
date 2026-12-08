---
permalink: /cv.html
layout: cv
title: cv
description: "Joseph Welling's CV"
name: Joseph Welling
links:
  - icon: faGithub
    text: jsphwllng
    url: https://github.com/jsphwllng
  - icon: faLinkedin
    text: jsphw
    url: https://linkedin.com/in/jsphw
  - icon: faGlobe
    text: josephwelling.com
    url: https://josephwelling.com
  - icon: faEnvelope
    text: jsphwllng@gmail.com
    url: mailto:jsphwllng@gmail.com
summary: >-
  Berlin-based Platform Engineer with 6 years of experience building secure cloud infrastructure on AWS and Kubernetes.
  Focused on harness engineering: the access, shared config, tool permissions and spend controls that let a whole company use AI coding agents safely.
  Known for delivering measurable cost savings and making technical concepts accessible to engineers through mentorship and internal training.
work:
  - role: Senior Platform Engineer
    org: Whereby
    dates: Jun 2023 – Present
    bullets:
      - Built Whereby's Claude Code harness on AWS Bedrock, letting engineers use AI on customer-data workloads without onboarding a new subprocessor.
      - "Enforced agent guardrails in Terraform: a default-deny MCP allowlist tied to security review, an SCP-backed Bedrock budget kill switch, and CloudTrail usage reporting to spot runaway agent loops."
      - Investigated and implemented AWS cost-saving measures achieving $57,567 in annual savings.
      - Designed multi-region databases with disaster recovery, tested restores and an automated migration pipeline.
      - Architected a testing strategy for blue/green EKS deployment pipelines and set up service, business-level and Lambda alerting across the platform.
  - role: Platform Engineer
    org: Scout24
    dates: Dec 2021 – Jun 2023
    bullets:
      - Built systems for deploying applications within the Cloud Infrastructure team; developed custom Kubernetes controllers.
      - Planned and executed a six-cluster Kubernetes upgrade with zero downtime.
  - role: Backend Engineer
    org: Alteos
    dates: Jan 2021 – Dec 2021
    bullets:
      - Developed APIs and managed databases across authentication, finance-related services, and data processing using TypeScript and Golang on AWS/Kubernetes/PostgreSQL.
      - Performed database migrations without any product downtime.
      - Rewrote the testing infrastructure, moving tests and deployments from Jenkins to GitHub Actions.
projects:
  - name: Claude devbox
    url: https://josephwelling.com/blog/claude_devbox
    text: sandboxed EC2 harness for coding agents, away from laptop credentials.
  - name: Harness engineering Claude Code
    url: https://josephwelling.com/blog/claude_guardrails
    text: write-up on AI harness.
volunteering:
  - role: Python Instructor
    org: ReDI School
    dates: Sep 2024 – Present
    bullets:
      - Teach the Python Fundamentals, Project Management and Data Analytics tracks.
      - Give 1:1 career and technical support, and organise mock interviews with industry professionals.
skills:
  - name: Agent harness
    items: Claude Code, AWS Bedrock, MCP, hooks, permission policies, agent sandboxing
  - name: Languages
    items: TypeScript, Golang, Python, Bash
  - name: Cloud/Infra
    items: AWS, Terraform, Kubernetes, Helm, ArgoCD, Linux
  - name: Data/Workflow
    items: Dagster, PostgreSQL, Redis, DBT, Metabase
  - name: DevEx/CI
    items: GitHub Actions, Jenkins, build pipelines, artifact management
  - name: Observability
    items: Datadog, Prometheus, Grafana, Opensearch, SLOs, on-call
---
