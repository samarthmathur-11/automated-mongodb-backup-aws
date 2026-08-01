# 🚀 Automated MongoDB Backup System on AWS

![AWS](https://img.shields.io/badge/AWS-Cloud-orange?style=for-the-badge&logo=amazon-aws)
![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![MongoDB](https://img.shields.io/badge/MongoDB-7.0-green?style=for-the-badge&logo=mongodb)
![Lambda](https://img.shields.io/badge/AWS_Lambda-Serverless-orange?style=for-the-badge&logo=aws-lambda)
![S3](https://img.shields.io/badge/Amazon_S3-Storage-red?style=for-the-badge&logo=amazon-s3)

> **Global Professional Internship (GPI) Project**
> Cloud Counselage Pvt. Ltd. | Cloud Computing Domain

---

## 📌 Project Overview

This project presents a fully automated **MongoDB database backup system** built on **Amazon Web Services (AWS)** as a Proof of Concept (PoC). The system eliminates manual backup effort by using a serverless, event-driven architecture that automatically backs up a MongoDB database every day at **2:00 AM IST** — with zero human intervention.

---

## 🎯 Problem Statement

At Cloud Counselage, the IT team was manually taking MongoDB backups on an AWS EC2 instance every day. This process was:

- ❌ Time-consuming and repetitive
- ❌ Error-prone — backups could be missed or delayed
- ❌ No automated notifications on success or failure
- ❌ No centralized secure storage for backup files
- ❌ No audit trail of backup activities

---

## ✅ Solution

A **serverless, event-driven backup pipeline** using 7 AWS services:

```
EventBridge Scheduler → AWS Lambda → AWS SSM → EC2 (mongodump)
→ Amazon S3 → Amazon SNS (Email) → CloudWatch (Logs)
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    AWS Cloud (ap-south-1)                    │
│                                                              │
│  ┌──────────────┐    ┌──────────────┐    ┌───────────────┐  │
│  │  EventBridge │───▶│ AWS Lambda   │───▶│   AWS SSM     │  │
│  │  Scheduler   │    │ (Python 3.12)│    │ (Remote Exec) │  │
│  │ cron(0 2***?*)    └──────────────┘    └───────┬───────┘  │
│  └──────────────┘                                │          │
│                                                  ▼          │
│  ┌──────────────┐    ┌──────────────┐    ┌───────────────┐  │
│  │ Amazon SNS   │◀───│ AWS Lambda   │    │  Amazon EC2   │  │
│  │ (Email Alert)│    │ (Result)     │    │ + MongoDB 7.0 │  │
│  └──────────────┘    └──────────────┘    └───────┬───────┘  │
│                                                  │          │
│  ┌──────────────┐    ┌──────────────┐            │          │
│  │  CloudWatch  │    │  Amazon S3   │◀───────────┘          │
│  │    (Logs)    │    │   (Backup)   │                        │
│  └──────────────┘    └──────────────┘                        │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚙️ AWS Services Used

| Service | Purpose |
|---|---|
| 🖥️ **Amazon EC2** | Cloud server hosting MongoDB 7.0 (Ubuntu 24.04, t2.micro) |
| ⚡ **AWS Lambda** | Serverless backup orchestrator (Python 3.12 + boto3) |
| 🔧 **AWS SSM** | Remote command execution on EC2 without SSH |
| 📦 **Amazon S3** | Encrypted backup storage with versioning & lifecycle rules |
| ⏰ **EventBridge Scheduler** | Daily cron trigger at 2:00 AM IST |
| 📧 **Amazon SNS** | Real-time email notifications on success/failure |
| 📊 **Amazon CloudWatch** | Lambda execution logging and monitoring |
| 🔐 **AWS IAM** | Role-based access control (least privilege) |

---

## 🔄 How It Works — Step by Step

```
Step 1️⃣  → EventBridge fires daily cron trigger at 2:00 AM IST
Step 2️⃣  → Lambda function (Python) receives the trigger
Step 3️⃣  → Lambda sends mongodump command to EC2 via AWS SSM
Step 4️⃣  → EC2 runs mongodump → creates MongoDB backup
Step 5️⃣  → Backup compressed into .tar.gz archive
Step 6️⃣  → Backup uploaded to Amazon S3 bucket (encrypted)
Step 7️⃣  → Lambda publishes result to Amazon SNS
Step 8️⃣  → SNS sends email notification (success or failure)
Step 9️⃣  → CloudWatch logs all execution details automatically
```

---

## 🛠️ Tech Stack

```
Cloud Platform  : Amazon Web Services (AWS) — ap-south-1 (Mumbai)
Language        : Python 3.12
SDK             : boto3 (AWS SDK for Python)
Database        : MongoDB 7.0 (Community Edition)
Backup Tool     : mongodump
CLI Tool        : AWS CLI v2
OS              : Ubuntu Server 24.04 LTS
Cost            : $0 (AWS Free Tier)
```

---

## 📁 Repository Structure

```
automated-mongodb-backup-aws/
│
├── 📁 lambda/
│   └── lambda_function.py          # AWS Lambda backup function (Python 3.12)
│
├── 📄 GPI_Project_Report.docx      # Complete project report
├── 📄 Software_Design_Specification.docx  # SDS document
├── 📊 SRS_Filled.xlsx              # Software Requirement Specification
├── 📊 Project_Charter_Filled.xlsx  # Project Charter
├── 📊 Project_Schedule_Filled.xlsx # Project Schedule
├── 📊 RAID_Log_Filled.xlsx         # RAID Log
├── 📊 Lessons_Learnt_Log_Filled.xlsx # Lessons Learnt Log
├── 📊 REQ_Filled.xlsx              # Requirement Elicitation Questionnaire
│
└── README.md                       # Project documentation
```

---

## 🔑 Key Features

- ✅ **Fully Automated** — Zero manual intervention after setup
- ✅ **Scheduled Daily** — Runs every day at 2:00 AM IST via cron
- ✅ **Secure** — SSE-S3 encryption, IAM least-privilege, no SSH needed
- ✅ **Reliable** — Real-time email alerts on success and failure
- ✅ **Cost-Effective** — Entire solution runs within AWS Free Tier ($0)
- ✅ **Monitored** — CloudWatch logs every execution automatically
- ✅ **Scalable** — Can extend to multiple databases with minimal changes

---

## 📊 Targeted vs Achieved Output

| Target | Achieved | Status |
|---|---|---|
| Automate MongoDB backup | Lambda triggers mongodump via SSM automatically | ✅ Achieved |
| Daily scheduling | EventBridge cron runs every day at 2 AM IST | ✅ Achieved |
| Secure cloud storage | Encrypted backup in S3 with versioning & 30-day lifecycle | ✅ Achieved |
| Email notifications | SNS email received on success and failure | ✅ Achieved |
| Zero cost solution | Entire system within AWS Free Tier | ✅ Achieved |
| Monitoring & logs | CloudWatch logs all Lambda executions | ✅ Achieved |
| Complete PoC delivery | Full pipeline tested and validated end-to-end | ✅ Achieved |

---

## 🚀 AWS Resources Created

| Resource | Name | Region |
|---|---|---|
| EC2 Instance | mongodb-server | ap-south-1 |
| S3 Bucket | mongodb-backup-gpi | ap-south-1 |
| Lambda Function | mongodb-backup-function | ap-south-1 |
| EventBridge Schedule | mongodb-daily-backup | ap-south-1 |
| SNS Topic | mongodb-backup-alerts | ap-south-1 |
| IAM Role (Lambda) | lambda-mongodb-backup-role | Global |
| IAM Role (EC2) | ec2-ssm-role | Global |
| CloudWatch Log Group | /aws/lambda/mongodb-backup-function | ap-south-1 |

---

## 🔮 Future Scope

- 🔄 Backup restoration automation from S3
- 🌍 Multi-region backup replication
- 📈 CloudWatch monitoring dashboard
- 🗄️ Scale to multiple MongoDB databases
- ☁️ MongoDB Atlas integration for enterprise use
- 🛡️ Disaster recovery implementation

---

## 👤 Author

**Samarth Mathur**
- 🎓 BCA — Cloud Computing & Cyber Security | Semester 5
- 🏛️ Sri Balaji University, Pune
- 🏢 Internship: Cloud Counselage Pvt. Ltd. (Apr 2026 – Jun 2026)
- 💼 Roll Number: BCA2403037

---

## 📄 License

This project was developed as part of the **Global Professional Internship (GPI)** program at **Cloud Counselage Pvt. Ltd.**

---

⭐ **If you found this project helpful, please give it a star!** ⭐
