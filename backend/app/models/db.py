"""SQLAlchemy database models"""

from datetime import datetime
from sqlalchemy import Column, String, Float, Integer, DateTime, JSON, Enum
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()


class JobStatus(str, enum.Enum):
    """Job status enumeration"""
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ProcessingJob(Base):
    """Video processing job model"""
    __tablename__ = "processing_jobs"

    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), nullable=False, index=True)
    filename = Column(String(255), nullable=False)
    original_path = Column(String(512), nullable=False)
    processed_path = Column(String(512), nullable=True)
    status = Column(Enum(JobStatus), default=JobStatus.QUEUED, index=True)
    progress = Column(Float, default=0.0)
    
    # Video metadata
    video_metadata = Column(JSON, nullable=True)
    
    # Detection results
    detection_results = Column(JSON, nullable=True)
    
    # Processing options
    processing_options = Column(JSON, nullable=True)
    
    # Error information
    error_message = Column(String(512), nullable=True)
    
    # Timing
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    
    # Processing metrics
    duration_seconds = Column(Float, nullable=True)
    gpu_utilization = Column(Float, nullable=True)
    
    def __repr__(self):
        return f"<ProcessingJob {self.id}>"


class User(Base):
    """User model"""
    __tablename__ = "users"

    id = Column(String(36), primary_key=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255), nullable=True)
    is_active = Column(Integer, default=1)
    
    # Consent tracking
    has_accepted_terms = Column(Integer, default=0)
    terms_accepted_at = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<User {self.email}>"


class AuditLog(Base):
    """Audit log for compliance tracking"""
    __tablename__ = "audit_logs"

    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), nullable=False, index=True)
    job_id = Column(String(36), nullable=True, index=True)
    action = Column(String(100), nullable=False)
    details = Column(JSON, nullable=True)
    ip_address = Column(String(45), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f"<AuditLog {self.id}>"
