![AWS Portfolio](https://img.shields.io/badge/AWS-Lab_01_Serverless_API-orange?style=for-the-badge&logo=amazonaws)

📘 Lab 1 — Serverless Portfolio API (Lambda + API Gateway + DynamoDB)

AWS Portfolio 2025 — Solutions Architect Sprint

Executive Summary

This lab implements a lightweight serverless application using API Gateway (HTTP API), AWS Lambda, and Amazon DynamoDB. The API supports simple create (POST) and read (GET) operations for storing and retrieving portfolio items.

The purpose of the lab is to practice core SAA and DVA skills: event-driven compute, API routing, IAM role permissions, DynamoDB schema design, and end-to-end troubleshooting with CloudWatch Logs. The result is a fast, scalable, cost-efficient API suitable for microservices, prototypes, and real-world serverless workloads.

Client
  |
  | HTTPS (POST/GET)
  v
API Gateway (HTTP API, prod stage)
  |
  | Lambda Proxy Integration
  v
AWS Lambda (portfolio-api)
  |
  | boto3 PutItem / GetItem
  v
DynamoDB Table (portfolio_items)
  |
  v
CloudWatch Logs (observability)

AWS Services Used
Service	Purpose
API Gateway HTTP API	Defines routes (POST /, GET /), handles HTTPS, triggers Lambda
AWS Lambda (Python 3.12)	Executes API logic, parses event, performs CRUD operations
Amazon DynamoDB	Stores portfolio items (id → data) in a serverless NoSQL table
IAM	Lambda execution role + least-privilege policies; API Gateway invocation permissions
CloudWatch Logs	Capture runtime logs and errors for debugging
AWS CLI / PowerShell	Deployed API, Lambda, and permissions programmatically
Technical Goals

Build a functional serverless REST-style API without servers or containers.

Use HTTP API with Lambda Proxy Integration (SAA exam topic).

Implement CRUD-like access patterns via DynamoDB.

Enforce role separation and least privilege with SSO profiles.

Troubleshoot using CloudWatch Logs.

Produce reproducible IaC and CLI workflows for portfolio demonstration.

AWS Services Used
Service	Purpose
API Gateway HTTP API	Defines routes (POST /, GET /), handles HTTPS, triggers Lambda
AWS Lambda (Python 3.12)	Executes API logic, parses event, performs CRUD operations
Amazon DynamoDB	Stores portfolio items (id → data) in a serverless NoSQL table
IAM	Lambda execution role + least-privilege policies; API Gateway invocation permissions
CloudWatch Logs	Capture runtime logs and errors for debugging
AWS CLI / PowerShell	Deployed API, Lambda, and permissions programmatically
Technical Goals

Build a functional serverless REST-style API without servers or containers.

Use HTTP API with Lambda Proxy Integration (SAA exam topic).

Implement CRUD-like access patterns via DynamoDB.

Enforce role separation and least privilege with SSO profiles.

Troubleshoot using CloudWatch Logs.

Produce reproducible IaC and CLI workflows for portfolio demonstration.

Security Controls

No static credentials used; IAM SSO profile (SAA_Training) enforced.

Execution role limited only to DynamoDB and CloudWatch Logs.

API Gateway → Lambda use scoped sourceArn to single API ID.

No secrets or PII stored in Lambda code.

DynamoDB uses PAY_PER_REQUEST to avoid provisioned capacity cost.

Cost Breakdown (Estimated)
Service	Cost	Notes
Lambda	~$0.00	Free-tier friendly; few ms/runtime
API Gateway HTTP API	<$0.01/mo	Very low cost for light usage
DynamoDB	<$0.01/mo	PAY_PER_REQUEST keeps cost negligible
CloudWatch Logs	~$0.02–$0.10/mo	Depends on log volume; minimal

Total expected cost for lab: ~$0.05–$0.20

Lessons Learned

Understanding sourceArn patterns is crucial for HTTP API integrations.

DynamoDB table must exist before Lambda operations.

Event structure for HTTP APIs differs from REST APIs.

IAM SSO permissions and iam:PassRole must be scoped correctly.

Always check CloudWatch logs when status codes do not match expectations.