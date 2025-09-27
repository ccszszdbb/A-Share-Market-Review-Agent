# tools.py
import datetime

# --- 模拟函数 ---
# TODO: 将来用真实的API调用替换这些函数的内部实现

def get_market_indices(date: str) -> dict:
    """获取大盘指数表现和成交额 (模拟)"""
    print(f"🛠️ Tool: a获取大盘指数，日期: {date}")
    return {
        "sh_index": {"close": 3050.55, "change_pct": -0.98},
        "sz_index": {"close": 10250.11, "change_pct": -1.12},
        "cy_index": {"close": 2150.88, "change_pct": -1.53},
        "total_turnover": 21400.0, # 亿元
        "sh_turnover": 9800.0,
        "sz_turnover": 11600.0
    }

def get_limit_up_stocks(date: str) -> List[Dict]:
    """获取当日涨停股列表 (模拟)"""
    print(f"🛠️ Tool: 获取涨停股数据，日期: {date}")
    return [
        {"code": "600XXX", "name": "养元饮品", "limit_up_days": 3, "concepts": "国产芯片,大消费"},
        {"code": "60XXXX", "name": "嘉泽新能", "limit_up_days": 2, "concepts": "风电,绿电"},
        {"code": "300XXX", "name": "威力传动", "limit_up_days": 1, "concepts": "风电,机器人"},
        {"code": "000XXX", "name": "深华发A", "limit_up_days": 2, "concepts": "机器人,国企改革"},
        # ... 更多模拟数据
    ]

def get_yesterday_limit_up_performance(date: str) -> List[Dict]:
    """获取昨日涨停股今日表现 (模拟)"""
    print(f"🛠️ Tool: 获取昨日涨停股表现，日期: {date}")
    # 假设今天是9月26日，这里获取的是9月25日涨停股在26日的表现
    return [
        {"code": "600XX1", "name": "华软科技", "yesterday_limit_up_days": 5, "today_change_pct": -10.04},
        {"code": "600XX2", "name": "联美控股", "yesterday_limit_up_days": 4, "today_change_pct": -10.03},
        {"code": "000XX1", "name": "蓝丰生化", "yesterday_limit_up_days": 4, "today_change_pct": 10.00},
        # ... 更多模拟数据
    ]

def get_60_day_high_stocks(date: str) -> List[Dict]:
    """获取创60日新高股票列表 (模拟)"""
    print(f"🛠️ Tool: 获取60日新高个股，日期: {date}")
    return [
        {"code": "300XXX", "name": "威力传动", "concepts": "风电,机器人"},
        {"code": "60XXXX", "name": "日月股份", "concepts": "风电"},
        {"code": "688XXX", "name": "赛微微电", "concepts": "半导体,国产芯片"},
        # ... 更多模拟数据
    ]
    
def get_dragon_list_data(date: str) -> List[Dict]:
    """获取龙虎榜数据 (模拟)"""
    print(f"🛠️ Tool: 获取龙虎榜数据，日期: {date}")
    return [
        {
            "code": "600XXX", "name": "养元饮品", "reason": "连续三个交易日内涨跌幅偏离值累计达到20%",
            "top_buyers": [
                {"brokerage": "中信证券上海分公司", "buy_amount": 8500.50, "sell_amount": 120.30, "type": "知名游资"},
                {"brokerage": "机构专用", "buy_amount": 7500.00, "sell_amount": 0, "type": "机构席位"},
            ],
            "top_sellers": [
                {"brokerage": "东方财富证券拉萨团结路第二证券营业部", "buy_amount": 50.10, "sell_amount": 9800.70, "type": "散户大本营"},
            ]
        },
        # ... 更多模拟数据
    ]
    
def get_stock_news_and_reasons(stock_code: str, date: str) -> str:
    """查询个股涨停原因 (模拟)"""
    print(f"🛠️ Tool: 查询个股涨停原因，代码: {stock_code}，日期: {date}")
    reasons = {
        "300XXX": "公司是风电专用减速器生产商，同时叠加机器人概念。",
        "600XXX": "公司通过参股长江存储间接涉及国产芯片领域，近期市场热点。"
    }
    return reasons.get(stock_code, "无特定公开驱动事件。")