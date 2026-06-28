# Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React/Next.js)                │
│  - Upload UI, Video Viewer, Job Panel, Before/After Preview │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────────┐
│                  API Gateway / Load Balancer                 │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────────┐
│            FastAPI Backend (api/routes.py)                  │
│  - Authentication, Upload handling, Job management           │
└──────────┬────────────────────────────────────┬──────────────┘
           │                                    │
     ┌─────▼──────┐                     ┌──────▼────────┐
     │  Redis     │                     │  PostgreSQL   │
     │  Job Queue │                     │  Database     │
     └─────┬──────┘                     └──────┬────────┘
           │                                    │
           ▼                                    ▼
   ┌──────────────────────────────────────────────┐
   │     Celery Workers (GPU-Accelerated)        │
   │  ┌──────────────────────────────────────┐   │
   │  │ Processing Pipeline:                 │   │
   │  │ 1. Metadata extraction               │   │
   │  │ 2. Watermark detection (CNN)         │   │
   │  │ 3. Restoration (classical/diffusion) │   │
   │  │ 4. Encoding & packaging              │   │
   │  └──────────────────────────────────────┘   │
   └──────────┬───────────────────────────┬──────┘
              │                           │
              ▼                           ▼
     ┌────────────────┐         ┌────────────────┐
     │   S3/Storage   │         │  FFmpeg/CUDA   │
     │   (Original)   │         │  (Processing)  │
     └────────────────┘         └────────────────┘
```

## Components

### Frontend
- **React/Next.js**: Modern UI framework
- **WebSocket**: Real-time progress updates
- **Before/After Comparison**: Interactive video viewer
- **Upload Management**: Chunked upload with resume

### Backend
- **FastAPI**: High-performance async API framework
- **SQLAlchemy**: ORM for database management
- **Celery**: Distributed task queue
- **Redis**: Message broker and caching

### ML Pipeline
- **Detection**: CNN-based watermark detection
- **Restoration**: Multiple techniques (classical, temporal, diffusion)
- **Quality Verification**: Artifact detection and metric computation

### Infrastructure
- **PostgreSQL**: Job metadata and audit logs
- **S3**: Video storage (original and processed)
- **Redis**: Job queue and caching
- **CUDA/TensorRT**: GPU acceleration

## Processing Pipeline

1. **Upload** → Chunked upload to S3
2. **Metadata Extraction** → FFprobe analysis
3. **Frame Decoding** → CUDA-accelerated decoding
4. **Watermark Detection** → CNN inference
5. **Region Segmentation** → Mask generation
6. **Restoration** → Adaptive technique selection
7. **Temporal Refinement** → Flicker/artifact removal
8. **Quality Verification** → Metric computation
9. **Encoding** → GPU-accelerated encoding
10. **Download Packaging** → Generate signed URLs

## Data Flow

```
User Upload
    ↓
[FastAPI] → Save chunks → S3
    ↓
[Celery Task] → Load video → FFmpeg
    ↓
[ML Pipeline] → Detection → Restoration
    ↓
[Encoding] → H.264/H.265/AV1 → S3
    ↓
[Notification] → WebSocket → Frontend
    ↓
User Download
```
