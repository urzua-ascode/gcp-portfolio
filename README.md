# GCP Portfolio 01

Cloud Run App structure with Terraform infrastructure

## Project Structure

- **app/**: Cloud Run application code
- **infra/**: Terraform infrastructure configuration

## Overview

This portfolio demonstrates a complete cloud deployment setup using Google Cloud Platform (GCP) and Terraform for Infrastructure as Code.

## Architecture Diagram

```mermaid
graph TB
    A["Developer"] -->|Code & Config| B["Git Repository"]
    B -->|CloudBuild| C["CI/CD Pipeline"]
    C -->|Build & Push| D["Container Registry"]
    D -->|Deploy| E["Cloud Run"]
    
    F["Terraform IaC"] -->|Manages| G["GCP Project"]
    G -->|Provisions| H["Networking<br/>VPC/Subnets"]
    G -->|Provisions| E
    G -->|Provisions| I["Cloud Storage<br/>Artifacts"]
    G -->|Provisions| J["IAM Roles<br/>& Permissions"]
    
    E -->|Serves| K["Client/Users"]
    
    style A fill:#e1f5ff
    style B fill:#f3e5f5
    style C fill:#fff9c4
    style D fill:#ffe0b2
    style E fill:#c8e6c9
    style F fill:#f1f8e9
    style G fill:#fce4ec
    style H fill:#e0f2f1
    style I fill:#fce4ec
    style J fill:#fce4ec
    style K fill:#e1f5ff
```

## Tech Stack

- **Cloud Platform**: Google Cloud Platform (GCP)
- **Container**: Cloud Run
- **Infrastructure as Code**: Terraform
- **CI/CD**: Cloud Build
- **Container Registry**: Google Container Registry (GCR)
