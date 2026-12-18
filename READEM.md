# AWS Lambda & Serverless API (Module 05)

A lightweight serverless JSON API built with **AWS Lambda (Python)** and exposed publicly through **Amazon API Gateway (HTTP API)** as part of the **Codemax Cloud & DevOps Internship**.

## Architecture
`Browser / Client → Amazon API Gateway (HTTP API) → AWS Lambda (codemax-serverless-api) → JSON Response`

## Objectives Completed
- Learned serverless computing fundamentals and the AWS Lambda execution model.
- Created and deployed the `codemax-serverless-api` Lambda function in `ap-southeast-2`.
- Connected Amazon API Gateway (HTTP API) as a public trigger (`codemax-serverless-api-API`).
- Added route and query parameter handling (`?action=greet&name=Siya` and `?action=modules`) with CORS headers.

## Live API Endpoints
- **Base Endpoint:** https://326mddt8x0.execute-api.ap-southeast-2.amazonaws.com/default/codemax-serverless-api
- **Greet Query:** https://326mddt8x0.execute-api.ap-southeast-2.amazonaws.com/default/codemax-serverless-api?action=greet&name=Siya
- **Modules Query:** https://326mddt8x0.execute-api.ap-southeast-2.amazonaws.com/default/codemax-serverless-api?action=modules
