# API Reference

## REST Endpoints

### Upload

**POST /api/upload**

Upload video file with chunked upload support.

Request:
```json
{
  "filename": "video.mp4",
  "chunk_index": 0,
  "total_chunks": 10,
  "chunk_data": "<binary>"
}
```

Response:
```json
{
  "job_id": "uuid",
  "chunk_index": 0,
  "total_chunks": 10,
  "status": "uploading"
}
```

### Processing

**POST /api/process/{job_id}**

Start processing for watermark detection and removal.

Request:
```json
{
  "detection_confidence_threshold": 0.5,
  "restoration_method": "adaptive",
  "output_codec": "h264",
  "output_quality": "high"
}
```

Response:
```json
{
  "job_id": "uuid",
  "status": "queued",
  "message": "Job queued for processing"
}
```

### Status

**GET /api/status/{job_id}**

Get current job status and progress.

Response:
```json
{
  "job_id": "uuid",
  "status": "processing",
  "progress": 45.5,
  "current_stage": "watermark_detection",
  "eta_seconds": 1200,
  "gpu_utilization": 85.3,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:35:00Z"
}
```

### Preview

**GET /api/preview/{job_id}**

Get before/after preview images.

Response:
```json
{
  "job_id": "uuid",
  "before_frames": ["url1", "url2"],
  "after_frames": ["url3", "url4"],
  "detection_visualization": "url5"
}
```

### Download

**GET /api/download/{job_id}**

Get signed download URL for processed video.

Response:
```json
{
  "job_id": "uuid",
  "download_url": "https://s3.../file.mp4?signature=...",
  "expires_in": 3600,
  "filename": "video_processed.mp4",
  "file_size": 524288000
}
```

### Cancel

**DELETE /api/job/{job_id}**

Cancel processing job and clean up resources.

Response:
```json
{
  "job_id": "uuid",
  "status": "cancelled",
  "message": "Job cancelled successfully"
}
```

### Metrics

**GET /api/metrics**

Get system metrics.

Response:
```json
{
  "gpu_utilization": 75.2,
  "memory_usage_gb": 12.5,
  "active_jobs": 5,
  "queue_size": 12,
  "active_workers": 4,
  "uptime_seconds": 86400
}
```

## WebSocket Events

### Progress Updates

**WS /ws/progress/{job_id}**

Real-time progress updates for a job.

Events:
```json
{
  "type": "progress_update",
  "job_id": "uuid",
  "stage": "watermark_detection",
  "progress": 45.5,
  "eta_seconds": 1200,
  "timestamp": "2024-01-15T10:35:00Z"
}
```

```json
{
  "type": "detection_complete",
  "job_id": "uuid",
  "watermark_count": 3,
  "confidence_scores": [0.92, 0.88, 0.85]
}
```

```json
{
  "type": "error",
  "job_id": "uuid",
  "error_message": "GPU memory exceeded"
}
```

```json
{
  "type": "complete",
  "job_id": "uuid",
  "status": "completed",
  "output_path": "s3://bucket/job_uuid.mp4",
  "processing_time_seconds": 3600
}
```
