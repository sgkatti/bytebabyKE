from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, ValidationError, validator


class BKEConfig(BaseModel):
    """Application configuration for a single pipeline execution."""

    input_path: Path = Field(..., description="Input CSV or Excel file path.")
    output_path: Path = Field(..., description="Output JSON file path.")
    vendor: Literal["nokia"] = Field(..., description="Vendor identifier.")
    technology: Literal["optical"] = Field(..., description="Technology domain.")
    verbose: bool = Field(False, description="Enable verbose logging.")
    confidence_threshold: float = Field(
        0.7,
        description="Minimum confidence required to accept a canonical metric mapping.",
        ge=0.0,
        le=1.0,
    )

    @validator("input_path", "output_path")
    def validate_paths(cls, value: Path) -> Path:
        if isinstance(value, str):
            value = Path(value)
        return value

    class Config:
        arbitrary_types_allowed = True
