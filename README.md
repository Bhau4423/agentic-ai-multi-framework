# Agentic AI Powered Multi-Framework Automation Framework using LangGraph

# Capston Project 

> Autonomous AI-powered Test Automation Framework capable of Requirement Analysis, Application Discovery, Framework Generation, Review, and Self-Healing using LangGraph.

## Project Overview

The **Agentic AI Powered Multi-Framework Automation Framework** demonstrates how Large Language Models (LLMs), LangGraph, and specialized AI Agents can collaborate to automatically generate, validate, review, and repair complete UI automation frameworks.

Unlike traditional automation frameworks, this project performs the complete software testing workflow autonomously:

* Requirement Analysis
* Application Discovery
* Requirement-to-UI Mapping
* Test Framework Generation
* Traceability Generation
* Automated Review
* Patch-Based Self-Healing
* Iterative Validation

The entire workflow is orchestrated using **LangGraph**, enabling stateful execution, conditional routing, and autonomous repair cycles.

---

# Project Goal

Develop an autonomous AI system capable of generating production-style automation assets directly from business requirements with minimal human intervention.

The framework supports multiple automation technologies and is designed to be easily extended to additional frameworks in the future.

---

# Business Problem

Traditional automation development involves numerous manual activities:

* Reading requirement documents
* Understanding business rules
* Creating test scenarios
* Discovering UI elements
* Designing Page Objects
* Writing automation scripts
* Performing reviews
* Fixing defects
* Maintaining traceability

These activities consume significant engineering effort and are prone to inconsistency.

This project automates those activities using specialized AI Agents.

---

# Key Features

* Multi-Agent AI Architecture
* LangGraph Workflow Orchestration
* Requirement Understanding
* Autonomous Application Discovery
* Semantic Requirement-to-UI Mapping
* Multi-Framework Code Generation
* Selenium Framework Generation
* Playwright Framework Generation
* Traceability Matrix Generation
* Automated Review Engine
* Hallucination Detection
* Locator Validation
* Assertion Validation
* Wait Validation
* Coverage Validation
* Missing Script Detection
* Edge Case Validation
* Patch-Based Self-Healing
* Iterative Review Cycle
* Generation Manifest
* Execution Reporting

---

# Technology Stack

## AI

* LangGraph
* LangChain
* Google Gemini
* Prompt Engineering
* Semantic Mapping

## Programming Language

* Python

## Automation

* Selenium (Java)
* Playwright (Python)

## Supporting Libraries

* Pydantic
* BeautifulSoup
* Playwright
* Selenium
* JSON
* CSV

---

# System Architecture

```text
                    Requirement Document
                              │
                              ▼
                Agent 1 – Requirement Analyst
                              │
                              ▼
                 requirement_analysis.json
                              │
                              ▼
                 Agent 2 – Discovery Agent
                              │
                              ▼
                     page_inventory.json
                              │
                              ▼
                Agent 3 – Generator Agent
                              │
         ┌────────────────────┼────────────────────┐
         ▼                    ▼                    ▼
 Page Objects          Test Scripts        Traceability
         │                    │                    │
         └────────────────────┼────────────────────┘
                              ▼
                 generation_manifest.json
                              │
                              ▼
            Agent 4 – Reviewer & Patch Agent
                              │
                    Review Findings
                              │
             ┌────────────────┴───────────────┐
             ▼                                ▼
        APPROVED                         REVIEWED
             │                                │
             ▼                                ▼
            END                    Patch Coordinator
                                            │
                                            ▼
                                      Patch Strategies
                                            │
                                            ▼
                                   Re-run Reviewer Agent
```

---

# LangGraph Workflow

```text
START

↓

Requirement Agent

↓

Discovery Agent

↓

Generator Agent

↓

Reviewer Agent

↓

Approval Node

├── APPROVED → END

└── REVIEWED

↓

Patch Coordinator

↓

Patch Strategies

↓

Reviewer Agent

↓

Maximum 5 Iterations

↓

END
```

---

# AI Agents

## Agent 1 – Requirement Analyst

Responsibilities

* Parse BRD / User Stories
* Extract Functional Requirements
* Generate Acceptance Criteria
* Generate Positive Scenarios
* Generate Negative Scenarios
* Generate Boundary Scenarios

Output

* requirement_analysis.json

---

## Agent 2 – Discovery Agent

Responsibilities

* Crawl application
* Discover pages
* Discover forms
* Discover UI elements
* Capture locators
* Build UI inventory

Output

* page_inventory.json

---

## Agent 3 – Generator Agent

Responsibilities

* Framework Selection
* Semantic Mapping
* Page Object Generation
* Test Script Generation
* Base Framework Generation
* Configuration Generation
* Traceability Matrix
* Generation Manifest

Outputs

* Java Selenium Framework
* Python Playwright Framework
* generation_manifest.json
* traceability_matrix.json

---

## Agent 4 – Reviewer & Self-Healing Agent

Validation Modules

* Assertion Reviewer
* Coverage Reviewer
* Wait Reviewer
* Locator Reviewer
* Missing Script Reviewer
* Traceability Reviewer
* Hallucination Reviewer
* Edge Case Reviewer

Patch Modules

* Assertion Patch
* Wait Patch
* Locator Patch
* Missing Script Patch
* Hallucination Patch

Maximum Review Iterations

* 5

Outputs

* review_report.json
* patch_report.json
* final_validation_report.json

---

# Supported Frameworks

Current

* Java + Selenium
* Python + Playwright

Future

* Cypress
* Robot Framework

---

# Generated Outputs

```text
requirement_analysis.json
page_inventory.json
scenario_mapping.json
traceability_matrix.json
generation_manifest.json
review_report.json
patch_report.json
final_validation_report.json
execution_summary.json
```

---

# Project Structure

```text
agents/
    requirement_agent/
    discovery_agent/
    generator_agent/
    reviewer_agent/

langgraph_workflow/

generated_framework/
    java_selenium/
    python_playwright/

output/

input/

main.py
```

---

# Future Enhancements

* Dashboard
* AI Planning Agent
* Test Data Generation
* API Automation
* Mobile Automation
* AI Test Prioritization
* Parallel Agent Execution
* Multi-Model Support
* Cloud Execution
* CI/CD Integration

---

# Author

**Shubham Patil**

Automation Test Engineer

Capstone Project

**Agentic AI Powered Multi-Framework Automation Framework using LangGraph**
