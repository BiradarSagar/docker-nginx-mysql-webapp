# Task Management Web Application Using Docker, Nginx & MySQL

A containerized Task Management Web Application built using Flask, MySQL, Nginx, Docker, and Docker Compose. The application allows users to create, view, update, and delete tasks through a web interface.

## Project Overview

This project demonstrates how to deploy a multi-container web application using Docker Compose, configure Nginx as a reverse proxy, integrate a Flask application with MySQL, and persist database data using Docker volumes.

## Architecture

```text
             User / Browser
                   |
             http://localhost:8080
                   |
             Nginx Container
             (Port 8080:80)
                   |
             Flask Application
             (Gunicorn :5000)
                   |
              MySQL Container
                (Port 3306)
                   |
             Docker Volume
             (Persistent Data)
```

## Technologies Used

- Python and Flask
- MySQL 8.0
- Nginx
- Gunicorn
- Docker
- Docker Compose
- Docker Bridge Network
- Docker Volumes
- Git and GitHub

## Features

- Add new tasks
- View all tasks
- Update task status
- Delete tasks
- MySQL database integration
- Nginx reverse proxy configuration
- Multi-container deployment using Docker Compose
- Persistent database storage using Docker volumes
- Container health checks
- Environment-variable-based configuration

## Project Structure

```text
docker-nginx-mysql-webapp/
├── app/
│   ├── static/
│   ├── templates/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   └── .dockerignore
├── database/
│   └── init.sql
├── nginx/
│   └── nginx.conf
├── screenshots/
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Prerequisites

- Docker Desktop
- Docker Compose
- Git

## Installation and Deployment

### 1. Clone the repository

```bash
git clone https://github.com/BiradarSagar/docker-nginx-mysql-webapp.git
cd docker-nginx-mysql-webapp
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and configure strong passwords for MySQL.

Never upload your actual `.env` file to GitHub.

### 3. Build and start containers

```bash
docker compose up -d --build
```

### 4. Verify containers

```bash
docker compose ps
```

### 5. Access the application

Open your browser:

```text
http://localhost:8080
```

## Useful Docker Commands

View running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f app
```

View MySQL logs:

```bash
docker compose logs -f mysql
```

View Nginx logs:

```bash
docker compose logs -f nginx
```

Stop containers:

```bash
docker compose down
```

Stop containers and remove database volume:

```bash
docker compose down -v
```

**Warning:** `docker compose down -v` deletes the persistent MySQL data volume.

## Key Concepts Demonstrated

- Dockerfile creation and image building
- Multi-container orchestration using Docker Compose
- Nginx reverse proxy
- Container-to-container communication
- Docker bridge networking and service-name DNS
- MySQL initialization scripts
- Environment variable configuration
- Docker volume-based data persistence
- Container health checks
- Application troubleshooting through container logs

## Application Screenshot

### Task Management Dashboard

![Task Management Dashboard](screenshots/dashboard.png)

## Author

**Sagar Biradar**

- GitHub: https://github.com/BiradarSagar

- Jenkins Poll SCM Practical 5 - Testing automatic build trigger.
- ## Jenkins Poll SCM Testing

This change is created to test automatic
Jenkins build triggering through Poll SCM.

Test Number: 2

## GitHub Webhook Test

Testing automatic Jenkins build triggering through GitHub Webhooks.
