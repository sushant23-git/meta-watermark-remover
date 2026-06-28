"""Upload handling service"""

import os
import logging
from typing import Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class UploadService:
    """Handle video uploads with chunking and resume capability"""

    def __init__(self, upload_dir: str = "./temp/uploads"):
        self.upload_dir = Path(upload_dir)
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    async def save_chunk(self, job_id: str, chunk_data: bytes, chunk_index: int, total_chunks: int) -> Optional[str]:
        """
        Save a chunk of uploaded file.
        
        Returns filepath when all chunks are received.
        """
        chunk_dir = self.upload_dir / job_id
        chunk_dir.mkdir(exist_ok=True)
        
        chunk_path = chunk_dir / f"chunk_{chunk_index:06d}"
        chunk_path.write_bytes(chunk_data)
        
        logger.info(f"Saved chunk {chunk_index}/{total_chunks} for job {job_id}")
        
        # Check if all chunks received
        chunks_received = len(list(chunk_dir.glob("chunk_*")))
        if chunks_received == total_chunks:
            return await self.merge_chunks(job_id, chunk_dir, total_chunks)
        
        return None

    async def merge_chunks(self, job_id: str, chunk_dir: Path, total_chunks: int) -> str:
        """
        Merge all chunks into final video file.
        """
        output_path = self.upload_dir / f"{job_id}.mp4"
        
        with open(output_path, "wb") as output_file:
            for i in range(total_chunks):
                chunk_path = chunk_dir / f"chunk_{i:06d}"
                output_file.write(chunk_path.read_bytes())
                chunk_path.unlink()
        
        chunk_dir.rmdir()
        logger.info(f"Merged chunks for job {job_id} -> {output_path}")
        
        return str(output_path)

    def validate_file(self, filepath: str) -> bool:
        """
        Validate uploaded video file.
        """
        # Implementation pending
        return True
