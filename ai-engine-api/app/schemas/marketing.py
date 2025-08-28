# app/schemas/marketing.py

from pydantic import BaseModel
from typing import List, Optional

class ResearchSuggestions(BaseModel):
    suggestions: List[str]

class RecommendedGoals(BaseModel):
    recommendedGoals: List[str]

class StrategyRecommendations(BaseModel):
    strategyRecommendations: List[str]

class MarketingAssets(BaseModel):
    marketingAssets: List[str]

class ExecutionStatus(BaseModel):
    executionStatus: str
    details: Optional[str] = None
