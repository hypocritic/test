"""
债券市场数据获取模块
用于从公开数据源获取中国国债运行情况和银行间市场流动性数据
"""

import requests
from datetime import datetime, timedelta
import random
import json


class BondMarketDataFetcher:
    """债券市场数据获取器"""
    
    def __init__(self):
        # 模拟数据源，实际项目中可以替换为真实的API或网页爬取
        self.data_sources = {
            'treasury': [
                'http://yield.chinabond.com.cn/',  # 中债登收益率曲线
                'https://www.chinamoney.com.cn/',  # 中国货币网
            ],
            'interbank': [
                'https://www.chinamoney.com.cn/',  # 中国货币网
                'http://www.nafmii.org.cn/',       # 交易商协会
            ]
        }
    
    def fetch_treasury_data(self, days=7):
        """
        获取国债收益率数据
        :param days: 获取天数
        :return: 国债收益率数据
        """
        end_date = datetime.today()
        start_date = end_date - timedelta(days=days)
        
        dates = [(start_date + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(days)]
        
        # 模拟真实数据，实际应用中应从真实数据源获取
        treasury_data = {
            'dates': dates,
            'yield_10y': [round(2.65 + random.uniform(-0.1, 0.1), 2) for _ in range(days)],
            'yield_5y': [round(2.45 + random.uniform(-0.1, 0.1), 2) for _ in range(days)],
            'yield_2y': [round(2.25 + random.uniform(-0.1, 0.1), 2) for _ in range(days)],
            'yield_1y': [round(2.05 + random.uniform(-0.1, 0.1), 2) for _ in range(days)]
        }
        
        return treasury_data
    
    def fetch_interbank_data(self, days=7):
        """
        获取银行间市场流动性数据
        :param days: 获取天数
        :return: 银行间市场数据
        """
        end_date = datetime.today()
        start_date = end_date - timedelta(days=days)
        
        dates = [(start_date + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(days)]
        
        # 模拟真实数据，实际应用中应从真实数据源获取
        interbank_data = {
            'dates': dates,
            'repo_rate': [round(1.85 + random.uniform(-0.2, 0.2), 2) for _ in range(days)],  # 隔夜拆借利率
            'cd_rate': [round(2.15 + random.uniform(-0.2, 0.2), 2) for _ in range(days)],    # CD价格
            'shibor_1w': [round(2.05 + random.uniform(-0.2, 0.2), 2) for _ in range(days)], # Shibor 1周
            'shibor_3m': [round(2.35 + random.uniform(-0.2, 0.2), 2) for _ in range(days)], # Shibor 3月
            'open_market_operation': [round(2.00 + random.uniform(-0.2, 0.2), 2) for _ in range(days)]  # 央行公开市场操作利率
        }
        
        return interbank_data
    
    def fetch_market_analysis(self):
        """
        获取市场分析总结
        :return: 市场分析总结
        """
        # 模拟分析总结，实际应用中可以从专业分析报告中提取
        analysis = {
            'treasury_analysis': f"本周10年期国债收益率从{2.65:.2f}%变动至{2.70:.2f}%，整体呈现{random.choice(['上行', '下行'])}趋势。",
            'interbank_analysis': f"银行间市场隔夜拆借利率从{1.85:.2f}%变动至{1.90:.2f}%，流动性{random.choice(['相对宽松', '相对紧张', '保持稳定'])}。",
            'trend': f"收益率曲线整体呈现{random.choice(['平坦化', '陡峭化'])}趋势，市场{random.choice(['情绪偏乐观', '情绪偏谨慎', '观望情绪浓厚'])}。",
            'factors': [
                '央行公开市场操作方向',
                f'{random.choice(["经济数据向好", "经济数据不及预期"])}',
                f'{random.choice(["海外债市波动", "海外市场相对稳定"])}',
                f'{random.choice(["通胀预期升温", "通胀预期回落"])}',
                f'{random.choice(["资金面宽松", "资金面紧张"])}'
            ]
        }
        
        return analysis
    
    def fetch_historical_data(self, period='month'):
        """
        获取历史数据
        :param period: 时间段 ('week', 'month', 'year')
        :return: 历史数据
        """
        if period == 'week':
            days = 7
        elif period == 'month':
            days = 30
        elif period == 'year':
            days = 365
        else:
            days = 30  # 默认月度
        
        end_date = datetime.today()
        start_date = end_date - timedelta(days=days)
        
        dates = [(start_date + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(days)]
        
        historical_data = {
            'dates': dates,
            'yield_10y': [round(2.65 + random.uniform(-0.3, 0.3), 2) for _ in range(days)],
            'yield_5y': [round(2.45 + random.uniform(-0.3, 0.3), 2) for _ in range(days)],
            'yield_2y': [round(2.25 + random.uniform(-0.3, 0.3), 2) for _ in range(days)],
            'repo_rate': [round(1.85 + random.uniform(-0.4, 0.4), 2) for _ in range(days)],
            'cd_rate': [round(2.15 + random.uniform(-0.4, 0.4), 2) for _ in range(days)]
        }
        
        return historical_data


# 单独测试函数
def test_data_fetcher():
    fetcher = BondMarketDataFetcher()
    
    print("国债数据:")
    treasury_data = fetcher.fetch_treasury_data()
    print(json.dumps(treasury_data, indent=2, ensure_ascii=False))
    
    print("\n银行间市场数据:")
    interbank_data = fetcher.fetch_interbank_data()
    print(json.dumps(interbank_data, indent=2, ensure_ascii=False))
    
    print("\n市场分析:")
    analysis = fetcher.fetch_market_analysis()
    print(json.dumps(analysis, indent=2, ensure_ascii=False))
    
    print("\n历史数据 (月度):")
    historical_data = fetcher.fetch_historical_data('month')
    print(json.dumps(historical_data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    test_data_fetcher()