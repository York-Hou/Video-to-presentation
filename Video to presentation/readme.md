# Video to Presentation Service

This project automatically converts video lectures or presentations into clean, Marp-style Markdown slideshows.

## Tech Stack
- **Language**: Python 3.10+
- **Video Processing**: OpenCV (cv2)
- **API Framework**: FastAPI
- **Web Server**: Uvicorn
- **Containerization**: Docker, Docker Compose
- **CI/CD**: GitHub Actions
- **Code Quality**: Flake8, Black

## Quick Start

### 1. Install Dependencies
Make sure you have Python 3.10 or higher installed, then run:
```bash
pip install -r requirements.txt
```
### 2. Run Locally (Command Line)
Place your video in source_code/video_test.mp4, then execute:
```bash
python source_code/main.py
```

### 3. Start API Service
Using Docker Compose (recommended):
```bash
docker-compose up --build
```

Or run locally with Uvicorn:
```bash
Bashuvicorn source_code.api:app --reload
```

### 4. Code Quality & Testing
Run unit tests:
```bash
Bashpython source_code/test_recognizer.py
```
Check code style:
```bash
Bashflake8 source_code
black source_code
```

## Project Structure
- `documents/`: Requirements, design diagrams, and backlog
- `source_code/`: Core application logic
- `Dockerfile` & `docker-compose.yml`: Deployment configuration
- `.github/workflows/`: CI/CD pipelines

## API Endpoints (Examples)
- `GET /`: Health check
- `POST /api/v1/videos`: Register a new video
- `POST /api/v1/presentations/generate`: Trigger presentation generation
- `GET /api/v1/presentations/{id}`: Get task status