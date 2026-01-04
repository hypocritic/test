"""
测试脚本，验证债券市场分析系统功能
"""
import requests
import json
import time

def test_api_endpoints():
    base_url = "http://localhost:8080"
    
    print("测试债券市场分析系统API接口...")
    
    # 测试实时数据API
    print("\n1. 测试实时数据API...")
    try:
        response = requests.get(f"{base_url}/api/data")
        if response.status_code == 200:
            data = response.json()
            print("   ✓ 实时数据API正常")
            print(f"   - 国债数据日期范围: {data['treasury_data']['dates'][0]} 到 {data['treasury_data']['dates'][-1]}")
            print(f"   - 银行间市场数据日期范围: {data['interbank_data']['dates'][0]} 到 {data['interbank_data']['dates'][-1]}")
            print(f"   - 分析总结: {data['analysis_summary']['treasury_analysis']}")
        else:
            print(f"   ✗ 实时数据API返回错误状态码: {response.status_code}")
    except Exception as e:
        print(f"   ✗ 实时数据API测试失败: {e}")
    
    # 测试历史数据API - 月度
    print("\n2. 测试月度历史数据API...")
    try:
        response = requests.get(f"{base_url}/api/historical_data/month")
        if response.status_code == 200:
            data = response.json()
            print("   ✓ 月度历史数据API正常")
            print(f"   - 历史数据日期范围: {data['dates'][0]} 到 {data['dates'][-1]}")
            print(f"   - 数据点数量: {len(data['dates'])}")
        else:
            print(f"   ✗ 月度历史数据API返回错误状态码: {response.status_code}")
    except Exception as e:
        print(f"   ✗ 月度历史数据API测试失败: {e}")
    
    # 测试历史数据API - 年度
    print("\n3. 测试年度历史数据API...")
    try:
        response = requests.get(f"{base_url}/api/historical_data/year")
        if response.status_code == 200:
            data = response.json()
            print("   ✓ 年度历史数据API正常")
            print(f"   - 历史数据日期范围: {data['dates'][0]} 到 {data['dates'][-1]}")
            print(f"   - 数据点数量: {len(data['dates'])}")
        else:
            print(f"   ✗ 年度历史数据API返回错误状态码: {response.status_code}")
    except Exception as e:
        print(f"   ✗ 年度历史数据API测试失败: {e}")
    
    print("\n测试完成！")

if __name__ == "__main__":
    # 等待服务器启动
    time.sleep(2)
    test_api_endpoints()