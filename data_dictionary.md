# Data Dictionary: AI Jobs Dataset 2026

This document defines the schema, data types, and values for the processed columns in `ai_jobs_dataset_2026.csv` and `ai_jobs_dataset_2026.parquet`.

| Column Name | Data Type | Example Value | Description |
| :--- | :--- | :--- | :--- |
| **Job Title** | String | `Machine Learning Engineer` | The official title of the job posting. |
| **Company Name** | String | `BrainScale` | The name of the hiring organization. |
| **Company Industry** | String | `Technology` | The industry sector of the company (e.g., Finance, Healthcare, Software). |
| **Company Size** | String | `51-200 employees` | Categorized size of the company by number of employees. |
| **Job Location** | String | `San Francisco, CA` | Specific city or region of the job posting (or "Remote"). |
| **Remote / Hybrid / On-site** | String | `Hybrid` | Categorized work arrangement model: `Remote`, `Hybrid`, or `On-site`. |
| **Country** | String | `United States` | Inferred and standardized country of employment. |
| **Salary Range** | String | `$140,000 - $180,000` | The raw text representing salary range (or local currency ranges). |
| **Experience Level** | String | `Senior` | Standardized category of seniority: `Entry`, `Mid`, or `Senior`. |
| **Employment Type** | String | `Full-time` | Standardized job classification: `Full-time`, `Part-time`, `Contract`, or `Internship`. |
| **Required Skills** | String | `PyTorch, LLMs, Git` | Comma-separated tags of key skills and tools requested. |
| **Programming Languages Required**| String | `Python, C++` | Comma-separated list of programming languages required. |
| **AI Specialization** | String | `Generative AI` | Sub-specialty classification (e.g., `NLP`, `Computer Vision`, `MLOps`, `Data Science`, `Generative AI`). |
| **Education Requirements** | String | `Master's in Computer Science` | Required level of education/degree mentioned in posting. |
| **Years of Experience Required** | Integer | `5` | Minimum years of experience requested for the position. |
| **Job Description** | String | `We are seeking a senior AI Engineer...`| A textual snippet or full description detailing job responsibilities. |
| **Posting Date** | String | `2026-06-20` | Ingested and cleaned date of posting in `YYYY-MM-DD` format. |
| **Benefits Offered** | String | `Health insurance, 401(k), Equity` | Cleaned list of benefits, perks, and compensation options. |
| **Company Rating** | Float | `4.2` | The average score of the company on a scale from 1.0 to 5.0. |
| **Number of Applicants** | Integer | `42` | Number of applications submitted to this posting. |
| **Job URL** | String | `https://www.linkedin.com/jobs/view/123` | Clickable URL to the original job posting page. |
| **Data Collection Timestamp** | String | `2026-06-22T08:10:00Z` | Precise date and time when the record was ingested (ISO format). |
