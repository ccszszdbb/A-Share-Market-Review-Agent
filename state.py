# state.py
from typing import TypedDict, List, Dict, Optional

class ReportSections(TypedDict):
    """用于存储报告各个部分的最终文本"""
    market_overview: Optional[str]
    market_stage_analysis: Optional[str]
    theme_deep_dive: Optional[str]
    dragon_list_analysis: Optional[str]
    sector_rotation: Optional[str]
    first_limit_up_summary: Optional[str]
    peer_competition: Optional[str]
    new_high_summary: Optional[str]

class GraphState(TypedDict):
    """
    定义整个图的共享状态。
    这是所有Agent共享的“作战室白板”。
    """
    report_date: str  # 分析的日期, e.g., "2025-09-26"
    
    # 原始数据层: 由DataFetcher_Agent填充
    raw_data: Dict[str, any] 
    
    # 分析数据层: 由各个分析Agent填充的结构化数据, 如题材梯队等
    analyzed_data: Dict[str, any]
    
    # 报告文本层: 由各个分析Agent生成的报告文本片段
    report_sections: ReportSections
    
    # 最终报告
    final_report: Optional[str]