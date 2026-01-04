from flask import Flask, render_template, jsonify
import datetime
from src.data_fetcher import BondMarketDataFetcher

app = Flask(__name__)
data_fetcher = BondMarketDataFetcher()

@app.route('/')
def index():
    """主页路由"""
    return render_template('index.html')

@app.route('/api/data')
def get_market_data():
    """获取市场数据的API接口"""
    # 获取国债数据
    treasury_data = data_fetcher.fetch_treasury_data()
    
    # 获取银行间市场数据
    interbank_data = data_fetcher.fetch_interbank_data()
    
    # 获取市场分析总结
    analysis_summary = data_fetcher.fetch_market_analysis()
    
    return jsonify({
        'treasury_data': treasury_data,
        'interbank_data': interbank_data,
        'analysis_summary': analysis_summary
    })

@app.route('/api/historical_data/<period>')
def get_historical_data(period):
    """获取历史数据的API接口"""
    historical_data = data_fetcher.fetch_historical_data(period)
    return jsonify(historical_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)