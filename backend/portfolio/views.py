from rest_framework.decorators import api_view
from rest_framework.response import Response
import pandas as pd

def load_excel_data(path='data/stocks.xlsx'):
    df = pd.read_excel(path)
    holdings = []
    for _, row in df.iterrows():
        gain_loss = (row['Current Price'] - row['Avg Price']) * row['Quantity']
        holdings.append({
            "symbol": row["Symbol"],
            "name": row["Company Name"],
            "quantity": row["Quantity"],
            "avgPrice": row["Avg Price"],
            "currentPrice": row["Current Price"],
            "sector": row["Sector"],
            "marketCap": row["Market Cap"],
            "value": row["Current Price"] * row["Quantity"],
            "gainLoss": round(gain_loss, 2),
            "gainLossPercent": round((gain_loss / (row["Avg Price"] * row["Quantity"])) * 100, 2)
        })
    return holdings

@api_view(['GET'])
def holdings(request):
    data = load_excel_data()
    return Response(data)

@api_view(['GET'])
def allocation(request):
    return Response({
        "bySector": {"Technology": {"value": 250000, "percentage": 35.7}},
        "byMarketCap": {"Large": {"value": 455000, "percentage": 65.0}}
    })

@api_view(['GET'])
def performance(request):
    return Response({
        "timeline": [{"date": "2024-01-01", "portfolio": 650000, "nifty50": 21000, "gold": 62000}],
        "returns": {"portfolio": {"1month": 2.3}, "nifty50": {"1month": 1.8}, "gold": {"1month": -0.5}}
    })

@api_view(['GET'])
def summary(request):
    return Response({
        "totalValue": 700000,
        "totalGainLoss": 100000,
        "topPerformer": {"symbol": "INFY", "gainPercent": 28.5},
        "worstPerformer": {"symbol": "HDFC", "gainPercent": -2.1},
        "diversificationScore": 8.2,
        "riskLevel": "Moderate"
    })