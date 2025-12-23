# Job SaaS Django Application

## Overview

This is a Django-based SaaS application for job listings, search, and automated job result summarization using AI.
The app uses Celery for background task processing, 
Redis as a message broker, and integrates with OpenAI’s GPT models for generating structured summaries.

---

## Features

- Job search and listing
- Automated snapshot processing and summarization via Celery
- AI-powered summarization of job results
- User authentication and account management
- Dockerized environment for easy setup and deployment
- Supports multiple users and structured job listing storage

---

## Tech Stack

- **Backend:** Django, Django REST Framework
- **Task Queue:** Celery
- **Message Broker:** Redis
- **AI Integration:** OpenAI GPT via LangChain
- **Python Version:** 3.11+
- **Containerization:** Docker, Docker Compose

---

## Setup Instructions

### Prerequisites

- Docker & Docker Compose
- Python 3.11+
- Git

### Clone the Repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### Using Docker

Build and start the containers:

```bash
docker system prune -af
docker compose build --no-cache
docker compose up -d
```

### Local Development (Without Docker)

1. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Start the development server:

```bash
python manage.py runserver
```

---

## Usage

1. **Sign up / Log in** via the authentication system.
2. **Search jobs** using the search page.
3. Celery will process snapshots in the background and generate summaries.
4. **View results** on the results page.

---

## Celery Tasks

- `process_snapshots_and_summarize(llm_result_id)`: Processes snapshots linked to an LLMResult, generates summaries, and stores structured job listings.

---

## AI Integration

- **LangChain** and **OpenAI GPT** are used to summarize job listings.
- Structured output is generated using Pydantic schemas:

```python
class JobListingSchema(BaseModel):
    title: str
    job_url: str
    job_type: Optional[str]
    level: Optional[str]
    summary: Optional[str]
    salary: Optional[str]
    posted: Optional[str]
    applicants: Optional[int]
```

- Summaries are saved to `JobListingResult` model for each `LLMResult`.

---

## Models

- **LLMResult:** Stores the status and details of AI processing.
- **JobListingResult:** Stores structured job listing data.
- **Snapshot:** Stores raw job snapshot data.

---

## Environment Variables

Create a `.env` file and configure:

```
SECRET_KEY=<your-django-secret-key>
DEBUG=True
DATABASE_URL=<your-database-url>
REDIS_URL=redis://redis:6379/0
OPENAI_API_KEY=<your-openai-api-key>
```

---

## Docker Compose Services

- **web:** Django app running on port 8009
- **celery:** Background task processor
- **redis:** Message broker for Celery

---

## Contributing

1. Fork the repository
2. Create a new branch
3. Make changes
4. Submit a pull request

---

## License

MIT License

---

## Contact

For questions or suggestions, contact: **[Sunday Ige / sundayige.dev@gmail.com]**

