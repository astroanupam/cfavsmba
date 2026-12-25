from pydantic import BaseModel, Field, ConfigDict
from typing import Any

class BirthData(BaseModel):
    date: str | None = None
    time: str | None = None
    place: str | None = None
    timezone: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    verified: bool = False

class AnalysisRequest(BaseModel):
    model_config = ConfigDict(extra="allow")
    case_name: str = "Untitled Case"
    language: str = "en"
    birth_data: BirthData = Field(default_factory=BirthData)
    chart_settings: dict[str, Any] = Field(default_factory=lambda: {"zodiac":"sidereal", "ayanamsha":"Lahiri", "house_system":"whole_sign"})
    planets: dict[str, dict[str, Any]] = Field(default_factory=dict)
    houses: dict[str, float] = Field(default_factory=dict)
    divisional: dict[str, float] = Field(default_factory=dict)
    dasha: dict[str, Any] = Field(default_factory=dict)
    settings: dict[str, Any] = Field(default_factory=dict)

class CaseCreate(AnalysisRequest):
    pass
