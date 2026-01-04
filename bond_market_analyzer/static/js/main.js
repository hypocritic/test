// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', function() {
    // 显示当前日期
    const now = new Date();
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    document.getElementById('current-date').textContent = now.toLocaleDateString('zh-CN', options);

    // 初始化图表
    initCharts();

    // 绑定时间筛选按钮事件
    bindTimeFilterEvents();
});

// 初始化图表
function initCharts() {
    // 获取数据并绘制图表
    fetch('/api/data')
        .then(response => response.json())
        .then(data => {
            // 绘制国债收益率图表
            drawTreasuryChart(data.treasury_data);
            
            // 绘制银行间市场流动性图表
            drawInterbankChart(data.interbank_data);
            
            // 显示分析总结
            displayAnalysisSummary(data.analysis_summary);
        })
        .catch(error => {
            console.error('获取数据失败:', error);
            document.getElementById('analysisContent').innerHTML = '<p>数据加载失败，请稍后重试。</p>';
        });
}

// 绘制国债收益率图表
function drawTreasuryChart(data) {
    const ctx = document.getElementById('treasuryChart').getContext('2d');
    
    if (window.treasuryChart) {
        window.treasuryChart.destroy();
    }
    
    window.treasuryChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.dates,
            datasets: [
                {
                    label: '10年期国债收益率',
                    data: data.yield_10y,
                    borderColor: '#d32f2f',
                    backgroundColor: 'rgba(211, 47, 47, 0.1)',
                    tension: 0.1
                },
                {
                    label: '5年期国债收益率',
                    data: data.yield_5y,
                    borderColor: '#b71c1c',
                    backgroundColor: 'rgba(183, 28, 28, 0.1)',
                    tension: 0.1
                },
                {
                    label: '2年期国债收益率',
                    data: data.yield_2y,
                    borderColor: '#f44336',
                    backgroundColor: 'rgba(244, 67, 54, 0.1)',
                    tension: 0.1
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: '国债收益率曲线'
                },
                legend: {
                    position: 'top',
                }
            },
            scales: {
                y: {
                    beginAtZero: false,
                    title: {
                        display: true,
                        text: '收益率 (%)'
                    }
                },
                x: {
                    title: {
                        display: true,
                        text: '日期'
                    }
                }
            }
        }
    });
}

// 绘制银行间市场流动性图表
function drawInterbankChart(data) {
    const ctx = document.getElementById('interbankChart').getContext('2d');
    
    if (window.interbankChart) {
        window.interbankChart.destroy();
    }
    
    window.interbankChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.dates,
            datasets: [
                {
                    label: '隔夜拆借利率',
                    data: data.repo_rate,
                    borderColor: '#4caf50',
                    backgroundColor: 'rgba(76, 175, 80, 0.1)',
                    tension: 0.1
                },
                {
                    label: 'CD价格',
                    data: data.cd_rate,
                    borderColor: '#2196f3',
                    backgroundColor: 'rgba(33, 150, 243, 0.1)',
                    tension: 0.1
                },
                {
                    label: '央行公开市场操作利率',
                    data: data.open_market_operation,
                    borderColor: '#ff9800',
                    backgroundColor: 'rgba(255, 152, 0, 0.1)',
                    tension: 0.1
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: '银行间市场流动性指标'
                },
                legend: {
                    position: 'top',
                }
            },
            scales: {
                y: {
                    beginAtZero: false,
                    title: {
                        display: true,
                        text: '利率 (%)'
                    }
                },
                x: {
                    title: {
                        display: true,
                        text: '日期'
                    }
                }
            }
        }
    });
}

// 显示分析总结
function displayAnalysisSummary(summary) {
    const content = document.getElementById('analysisContent');
    content.innerHTML = `
        <p><strong>国债市场分析：</strong>${summary.treasury_analysis}</p>
        <p><strong>银行间市场分析：</strong>${summary.interbank_analysis}</p>
        <p><strong>市场趋势：</strong>${summary.trend}</p>
        <p><strong>主要影响因素：</strong></p>
        <ul>
            ${summary.factors.map(factor => `<li>${factor}</li>`).join('')}
        </ul>
    `;
}

// 绑定时间筛选按钮事件
function bindTimeFilterEvents() {
    const timeButtons = document.querySelectorAll('.time-btn');
    
    timeButtons.forEach(button => {
        button.addEventListener('click', function() {
            // 更新按钮状态
            timeButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');
            
            const period = this.getAttribute('data-period');
            const chartType = this.closest('.panel').querySelector('canvas').id.includes('treasury') ? 'treasury' : 'interbank';
            
            // 获取历史数据并更新图表
            fetch(`/api/historical_data/${period}`)
                .then(response => response.json())
                .then(data => {
                    if (chartType === 'treasury') {
                        drawTreasuryChartForPeriod(data, period);
                    } else {
                        drawInterbankChartForPeriod(data, period);
                    }
                })
                .catch(error => {
                    console.error('获取历史数据失败:', error);
                });
        });
    });
}

// 根据时间段绘制国债收益率图表
function drawTreasuryChartForPeriod(data, period) {
    const ctx = document.getElementById('treasuryChart').getContext('2d');
    
    if (window.treasuryChart) {
        window.treasuryChart.destroy();
    }
    
    window.treasuryChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.dates,
            datasets: [
                {
                    label: '10年期国债收益率',
                    data: data.yield_10y,
                    borderColor: '#d32f2f',
                    backgroundColor: 'rgba(211, 47, 47, 0.1)',
                    tension: 0.1
                },
                {
                    label: '5年期国债收益率',
                    data: data.yield_5y,
                    borderColor: '#b71c1c',
                    backgroundColor: 'rgba(183, 28, 28, 0.1)',
                    tension: 0.1
                },
                {
                    label: '2年期国债收益率',
                    data: data.yield_2y,
                    borderColor: '#f44336',
                    backgroundColor: 'rgba(244, 67, 54, 0.1)',
                    tension: 0.1
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: `国债收益率曲线 - ${getPeriodText(period)}`
                },
                legend: {
                    position: 'top',
                }
            },
            scales: {
                y: {
                    beginAtZero: false,
                    title: {
                        display: true,
                        text: '收益率 (%)'
                    }
                },
                x: {
                    title: {
                        display: true,
                        text: '日期'
                    }
                }
            }
        }
    });
}

// 根据时间段绘制银行间市场流动性图表
function drawInterbankChartForPeriod(data, period) {
    const ctx = document.getElementById('interbankChart').getContext('2d');
    
    if (window.interbankChart) {
        window.interbankChart.destroy();
    }
    
    window.interbankChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.dates,
            datasets: [
                {
                    label: '隔夜拆借利率',
                    data: data.repo_rate,
                    borderColor: '#4caf50',
                    backgroundColor: 'rgba(76, 175, 80, 0.1)',
                    tension: 0.1
                },
                {
                    label: 'CD价格',
                    data: data.cd_rate,
                    borderColor: '#2196f3',
                    backgroundColor: 'rgba(33, 150, 243, 0.1)',
                    tension: 0.1
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: `银行间市场流动性指标 - ${getPeriodText(period)}`
                },
                legend: {
                    position: 'top',
                }
            },
            scales: {
                y: {
                    beginAtZero: false,
                    title: {
                        display: true,
                        text: '利率 (%)'
                    }
                },
                x: {
                    title: {
                        display: true,
                        text: '日期'
                    }
                }
            }
        }
    });
}

// 获取时间段文本
function getPeriodText(period) {
    switch(period) {
        case 'week':
            return '本周';
        case 'month':
            return '月度';
        case 'year':
            return '年度';
        default:
            return '期间';
    }
}