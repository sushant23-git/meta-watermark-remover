"""Pydantic schemas for request/response validation"""

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, Dict, List


class UploadRequest(BaseModel):
    """Video upload request"""
    filename: str
    file_size: int
    chunk_index: int
    total_chunks: int


class ProcessRequest(BaseModel):
    """Processing request"""
    job_id: str
    detection_confidence_threshold: float = 0.5
    restoration_method: str = "adaptive"  # classical, temporal, diffusion
    output_codec: str = "h264"
    output_quality: str = "high"


class JobStatusResponse(BaseModel):
    """Job status response"""
    job_id: str
    status: str
    progress: float
    current_stage: str
    eta_seconds: Optional[float]
    error_message: Optional[str]
    created_at: datetime
    updated_at: datetime


class VideoMetadataResponse(BaseModel):
    """Video metadata"""
    resolution: tuple
    fps: float
    codec: str
    bitrate: str
    duration: float
    color_space: str
    audio_tracks: int


class WatermarkDetectionResponse(BaseModel):
    """Watermark detection results"""
    detection_count: int
    regions: List[Dict]
    confidence_scores: List[float]
    frame_ranges: List[tuple]
    processing_time_seconds: float


class UserCreateRequest(BaseModel):
    """User creation request"""
    email: EmailStr
    username: str
    password: str
    accept_terms: bool


class TokenResponse(BaseModel):
    """Authentication token response"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
