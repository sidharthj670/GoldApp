#!/usr/bin/env python3
"""
Tejas Networks Stock Analysis Script
Fetches and analyzes Tejas Networks stock data, financials, and market performance
"""

import json
from datetime import datetime
from typing import Dict, List, Optional

class TejasNetworkAnalyzer:
    """Analyzer for Tejas Networks stock and financial data"""
    
    def __init__(self):
        self.company_name = "Tejas Networks"
        self.symbol_nse = "TEJASNET"  # NSE symbol
        self.symbol_bse = "540595"    # BSE code
        self.base_urls = {
            'nse': 'https://www.nseindia.com',
            'bse': 'https://www.bseindia.com',
            'screener': 'https://www.screener.in',
            'moneycontrol': 'https://www.moneycontrol.com'
        }
        
    def get_stock_info(self) -> Dict:
        """Get basic stock information"""
        return {
            'company': 'Tejas Networks Limited',
            'nse_symbol': self.symbol_nse,
            'bse_code': self.symbol_bse,
            'industry': 'Telecom Equipment',
            'sector': 'Telecommunications',
            'exchange': 'NSE, BSE',
            'isin': 'INE483J01028'
        }
    
    def analyze_pe_ratio(self, current_price: float, eps: float) -> Dict:
        """Calculate and analyze PE ratio"""
        if eps <= 0:
            return {'pe_ratio': None, 'status': 'Negative EPS', 'analysis': 'Company is making losses'}
        
        pe_ratio = current_price / eps
        
        analysis = {
            'pe_ratio': round(pe_ratio, 2),
            'eps': eps,
            'current_price': current_price,
            'valuation': self._assess_pe_valuation(pe_ratio),
            'industry_comparison': self._compare_industry_pe(pe_ratio)
        }
        
        return analysis
    
    def _assess_pe_valuation(self, pe: float) -> str:
        """Assess if PE ratio indicates over/under valuation"""
        if pe < 15:
            return "Potentially Undervalued"
        elif pe < 25:
            return "Fairly Valued"
        elif pe < 35:
            return "Slightly Overvalued"
        else:
            return "Overvalued"
    
    def _compare_industry_pe(self, pe: float) -> Dict:
        """Compare with industry average PE"""
        # Telecom equipment industry average PE typically ranges 20-30
        industry_avg_pe = 25
        
        return {
            'industry_avg_pe': industry_avg_pe,
            'vs_industry': 'Below Average' if pe < industry_avg_pe else 'Above Average',
            'difference_percent': round(((pe - industry_avg_pe) / industry_avg_pe) * 100, 2)
        }
    
    def analyze_financial_metrics(self, financial_data: Dict) -> Dict:
        """Analyze key financial metrics"""
        analysis = {
            'revenue_growth': self._calculate_growth_rate(
                financial_data.get('revenue_current', 0),
                financial_data.get('revenue_previous', 0)
            ),
            'profit_margin': self._calculate_profit_margin(
                financial_data.get('net_profit', 0),
                financial_data.get('revenue_current', 0)
            ),
            'debt_analysis': self._analyze_debt(
                financial_data.get('total_debt', 0),
                financial_data.get('equity', 0)
            ),
            'liquidity': self._analyze_liquidity(
                financial_data.get('current_assets', 0),
                financial_data.get('current_liabilities', 0)
            )
        }
        
        return analysis
    
    def _calculate_growth_rate(self, current: float, previous: float) -> Dict:
        """Calculate growth rate"""
        if previous == 0:
            return {'growth_rate': None, 'status': 'No previous data'}
        
        growth = ((current - previous) / previous) * 100
        return {
            'growth_rate': round(growth, 2),
            'status': 'Positive' if growth > 0 else 'Negative',
            'trend': 'Growing' if growth > 10 else 'Stagnant' if growth > 0 else 'Declining'
        }
    
    def _calculate_profit_margin(self, profit: float, revenue: float) -> Dict:
        """Calculate profit margin"""
        if revenue == 0:
            return {'margin': None, 'status': 'No revenue'}
        
        margin = (profit / revenue) * 100
        return {
            'margin': round(margin, 2),
            'status': 'Profitable' if margin > 0 else 'Loss Making',
            'health': 'Excellent' if margin > 15 else 'Good' if margin > 10 else 'Moderate' if margin > 5 else 'Poor'
        }
    
    def _analyze_debt(self, debt: float, equity: float) -> Dict:
        """Analyze debt-to-equity ratio"""
        if equity == 0:
            return {'debt_equity_ratio': None, 'status': 'No equity data'}
        
        ratio = debt / equity
        return {
            'debt_equity_ratio': round(ratio, 2),
            'status': 'Low Debt' if ratio < 0.5 else 'Moderate Debt' if ratio < 1 else 'High Debt',
            'risk': 'Low' if ratio < 0.5 else 'Moderate' if ratio < 1 else 'High'
        }
    
    def _analyze_liquidity(self, current_assets: float, current_liabilities: float) -> Dict:
        """Analyze current ratio (liquidity)"""
        if current_liabilities == 0:
            return {'current_ratio': None, 'status': 'No liabilities data'}
        
        ratio = current_assets / current_liabilities
        return {
            'current_ratio': round(ratio, 2),
            'status': 'Good' if ratio > 1.5 else 'Adequate' if ratio > 1 else 'Poor',
            'liquidity_risk': 'Low' if ratio > 1.5 else 'Moderate' if ratio > 1 else 'High'
        }
    
    def identify_downtrend_reasons(self, market_data: Dict) -> List[Dict]:
        """Identify potential reasons for share price downtrend"""
        reasons = []
        
        # Check revenue decline
        if market_data.get('revenue_decline', False):
            reasons.append({
                'factor': 'Revenue Decline',
                'impact': 'High',
                'description': 'Declining revenue affects investor confidence and future growth prospects'
            })
        
        # Check profitability issues
        if market_data.get('loss_making', False):
            reasons.append({
                'factor': 'Loss Making',
                'impact': 'High',
                'description': 'Consistent losses reduce investor appetite and valuation'
            })
        
        # Check market sentiment
        if market_data.get('sector_outflow', False):
            reasons.append({
                'factor': 'Sector Outflow',
                'impact': 'Medium',
                'description': 'Telecom sector facing headwinds, leading to sector-wide selloff'
            })
        
        # Check competition
        if market_data.get('increased_competition', False):
            reasons.append({
                'factor': 'Increased Competition',
                'impact': 'High',
                'description': 'Intense competition from domestic and international players affecting market share'
            })
        
        # Check order book
        if market_data.get('order_book_decline', False):
            reasons.append({
                'factor': 'Order Book Decline',
                'impact': 'High',
                'description': 'Reduction in order book indicates weak future revenue visibility'
            })
        
        # Check regulatory issues
        if market_data.get('regulatory_concerns', False):
            reasons.append({
                'factor': 'Regulatory Concerns',
                'impact': 'Medium',
                'description': 'Regulatory changes or concerns affecting business operations'
            })
        
        # Check debt levels
        if market_data.get('high_debt', False):
            reasons.append({
                'factor': 'High Debt',
                'impact': 'Medium',
                'description': 'Elevated debt levels increase financial risk and interest burden'
            })
        
        return reasons
    
    def generate_analysis_report(self) -> str:
        """Generate comprehensive analysis report"""
        report = f"""
# Tejas Networks Limited - Comprehensive Stock Analysis Report
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Executive Summary
Tejas Networks Limited is a leading Indian telecommunications equipment company specializing in 
optical networking products and solutions. This report provides a comprehensive analysis of the 
company's financial performance, stock valuation, and factors affecting its share price.

## Company Overview
- **Company Name**: Tejas Networks Limited
- **NSE Symbol**: TEJASNET
- **BSE Code**: 540595
- **Industry**: Telecom Equipment
- **Sector**: Telecommunications
- **ISIN**: INE483J01028

## Key Analysis Areas
1. Financial Performance (P&L Analysis)
2. Stock Valuation (PE Ratio Analysis)
3. Share Price Trend Analysis
4. Future Plans and Growth Prospects
5. Reasons for Share Price Downtrend

## Note
This script provides the framework for analysis. Actual data needs to be fetched from:
- NSE/BSE websites for stock prices
- Company annual reports for financial data
- News sources for recent developments
- Screener.in or Moneycontrol for detailed financials

## Usage
To get real-time data, you would need to:
1. Use NSE/BSE APIs or web scraping (with proper permissions)
2. Access company annual reports
3. Subscribe to financial data providers
4. Use services like Screener.in, Moneycontrol, or Yahoo Finance APIs
"""
        return report

def main():
    """Main function to run analysis"""
    analyzer = TejasNetworkAnalyzer()
    
    print("=" * 80)
    print("TEJAS NETWORKS LIMITED - STOCK ANALYSIS")
    print("=" * 80)
    
    # Get company info
    info = analyzer.get_stock_info()
    print("\nCompany Information:")
    print(json.dumps(info, indent=2))
    
    # Generate report framework
    report = analyzer.generate_analysis_report()
    print("\n" + report)
    
    print("\n" + "=" * 80)
    print("NOTE: This script provides the analysis framework.")
    print("For actual data, please fetch from financial data sources.")
    print("=" * 80)

if __name__ == "__main__":
    main()
