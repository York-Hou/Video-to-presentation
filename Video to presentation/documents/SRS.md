# Software Requirements Specification (SRS)
## Video to Presentation Service

### 1. Introduction

#### 1.1 Purpose
The system automatically converts lecture or presentation videos into professional Marp-style Markdown slides, enabling quick reuse of video content as editable presentations.

#### 1.2 Scope
The service supports video upload/processing, frame extraction, automatic slide border detection, mock text recognition, Marp generation, and REST API access. Both desktop prototype and web service modes are provided.

#### 1.3 Intended Users
- Students recording lectures
- Teachers preparing course materials
- Engineers documenting technical talks

### 2. Overall Description

#### 2.1 Product Perspective
This is a lightweight, containerized tool that bridges raw video recordings and ready-to-use Marp presentations, aligning with the course goal “Video → Recognition → Presentation in md/marp”.

#### 2.2 Product Functions
- Extract representative frames from video
- Detect and crop presentation content area
- Recognize slide content (mock implementation)
- Generate Marp-compatible Markdown
- Provide REST API for remote triggering
- Export results to outcomes/ folder

#### 2.3 User Characteristics
Users have basic programming or Docker knowledge and can run Python scripts or Docker commands.

#### 2.4 Constraints
- Input must be a standard video file (mp4 supported)
- First version uses mock OCR only
- Processing time depends on video length

#### 2.5 Assumptions and Dependencies
- OpenCV is available for video handling
- Docker environment for production deployment
- Marp viewer for final preview

### 3. Specific Requirements

#### Functional Requirements
FR1. The system shall extract frames at configurable intervals.  
FR2. The system shall automatically detect presentation borders.  
FR3. The system shall crop slide content and save processed images.  
FR4. The system shall generate slide objects with title and content.  
FR5. The system shall build a complete Marp Markdown file.  
FR6. The system shall expose REST endpoints for video registration and presentation generation.  
FR7. The system shall support background processing of long videos.

#### Non-Functional Requirements
NFR1. Processing a 5-minute demo video shall complete within 90 seconds.  
NFR2. All generated images shall be stored in source_code/outcomes/.  
NFR3. The system shall be deployable via Docker Compose.  
NFR4. Unit tests and CI pipeline shall validate core modules.  
NFR5. The Markdown output shall be directly openable in Marp.
