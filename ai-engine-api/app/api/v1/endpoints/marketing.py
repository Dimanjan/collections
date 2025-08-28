# app/api/v1/endpoints/marketing.py

from fastapi import APIRouter, HTTPException
from app.schemas.marketing import (
    ResearchSuggestions,
    RecommendedGoals,
    StrategyRecommendations,
    MarketingAssets,
    ExecutionStatus
)
from app.utils.marketing_render import (
    renderResearchStep,
    renderGoalStep,
    renderStrategyStep,
    renderMaterialsStep,
    renderExecuteStep
)

router = APIRouter()

@router.get("/research", response_model=ResearchSuggestions)
def get_research_suggestions():
    try:
        suggestions = renderResearchStep()
        return suggestions
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/set-goal", response_model=RecommendedGoals)
def set_goal():
    try:
        recommended_goals = renderGoalStep()
        return recommended_goals
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/define-strategy", response_model=StrategyRecommendations)
def define_strategy():
    try:
        strategy_recommendations = renderStrategyStep()
        return strategy_recommendations
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/prepare-materials", response_model=MarketingAssets)
def prepare_materials():
    try:
        marketing_assets = renderMaterialsStep()
        return marketing_assets
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/execute", response_model=ExecutionStatus)
def execute_and_optimize():
    try:
        execution_status = renderExecuteStep()
        return execution_status
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
