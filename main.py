import os
import tushare as ts
from fastmcp import FastMCP
from datetime import datetime
import pandas as pd

mcp = FastMCP("Tushare MCP Server",stateless_http=True)
app = mcp.http_app()

# Initialize Tushare API
api_key = os.getenv('TUSHARE_API_KEY')
if not api_key:
    raise ValueError("TUSHARE_API_KEY environment variable is required")
ts.set_token(api_key)
pro = ts.pro_api()

@mcp.tool()
def get_fund_nav(
    ts_code: str = None,
    nav_date: str = None, 
    start_date: str = None,
    end_date: str = None,
    market: str = None
) -> str:
    """
    Query mutual fund net asset value data from Tushare.
    
    Args:
        ts_code: Fund code (e.g., '000001.OF')
        nav_date: Net value date (YYYYMMDD format)
        start_date: Start date (YYYYMMDD format)
        end_date: End date (YYYYMMDD format) 
        market: Market type (E=场内, O=场外)
    
    Returns:
        JSON string containing fund NAV data
    """
    try:
        df = pro.fund_nav(
            ts_code=ts_code,
            nav_date=nav_date,
            start_date=start_date,
            end_date=end_date,
            market=market
        )
        
        if df.empty:
            return "No data found for the specified parameters"
        
        return df.to_json(orient='records', indent=2, force_ascii=False)
        
    except Exception as e:
        return f"Error querying fund NAV data: {str(e)}"

@mcp.tool()
def get_fund_basic(
    ts_code: str = None,
    market: str = None,
    update_flag: str = None,
    status: str = "L"
) -> str:
    """
    Query basic information of mutual funds.
    
    Args:
        ts_code: Fund code
        market: Market type (E=场内, O=场外)
        update_flag: Update flag (1=是, 0=否)
        status: Status (D=Delisted, I=Not listing, L=Listed)
    
    Returns:
        JSON string containing fund basic information
    """
    try:
        df = pro.fund_basic(
            ts_code=ts_code,
            market=market,
            update_flag=update_flag,
            status=status
        )
        
        if df.empty:
            return "No fund data found for the specified parameters"
        
        return df.to_json(orient='records', indent=2, force_ascii=False)
        
    except Exception as e:
        return f"Error querying fund basic data: {str(e)}"

@mcp.tool()
def search_fund_by_name(fund_name: str, limit: int = 10) -> str:
    """
    Search funds by name.
    
    Args:
        fund_name: Fund name to search for
        limit: Maximum number of results to return
    
    Returns:
        JSON string containing matching funds
    """
    try:
        df = pro.fund_basic(status="L")
        
        if df.empty:
            return "No fund data available"
        
        matched_funds = df[df['name'].str.contains(fund_name, case=False, na=False)]
        
        if matched_funds.empty:
            return f"No funds found matching '{fund_name}'"
        
        result = matched_funds.head(limit)
        return result.to_json(orient='records', indent=2, force_ascii=False)
        
    except Exception as e:
        return f"Error searching funds: {str(e)}"

@mcp.tool()
def get_fund_manager(
    ts_code: str = None,
    ann_date: str = None,
    start_date: str = None,
    end_date: str = None
) -> str:
    """
    Query fund manager information.
    
    Args:
        ts_code: Fund code (e.g., '000001.OF')
        ann_date: Announcement date (YYYYMMDD format)
        start_date: Start date (YYYYMMDD format)
        end_date: End date (YYYYMMDD format)
    
    Returns:
        JSON string containing fund manager data
    """
    try:
        df = pro.fund_manager(
            ts_code=ts_code,
            ann_date=ann_date,
            start_date=start_date,
            end_date=end_date
        )
        
        if df.empty:
            return "No fund manager data found for the specified parameters"
        
        return df.to_json(orient='records', indent=2, force_ascii=False)
        
    except Exception as e:
        return f"Error querying fund manager data: {str(e)}"

@mcp.tool()
def get_fund_scale(
    ts_code: str = None,
    ann_date: str = None,
    start_date: str = None,
    end_date: str = None,
    period: str = None
) -> str:
    """
    Query fund scale information.
    
    Args:
        ts_code: Fund code (e.g., '000001.OF')
        ann_date: Announcement date (YYYYMMDD format)
        start_date: Start date (YYYYMMDD format)
        end_date: End date (YYYYMMDD format)
        period: Report period (e.g., '20230630')
    
    Returns:
        JSON string containing fund scale data
    """
    try:
        df = pro.fund_scale(
            ts_code=ts_code,
            ann_date=ann_date,
            start_date=start_date,
            end_date=end_date,
            period=period
        )
        
        if df.empty:
            return "No fund scale data found for the specified parameters"
        
        return df.to_json(orient='records', indent=2, force_ascii=False)
        
    except Exception as e:
        return f"Error querying fund scale data: {str(e)}"

@mcp.tool()
def get_fund_div(
    ts_code: str = None,
    ann_date: str = None,
    start_date: str = None,
    end_date: str = None,
    ex_date: str = None
) -> str:
    """
    Query fund dividend information.
    
    Args:
        ts_code: Fund code (e.g., '000001.OF')
        ann_date: Announcement date (YYYYMMDD format)
        start_date: Start date (YYYYMMDD format)
        end_date: End date (YYYYMMDD format)
        ex_date: Ex-dividend date (YYYYMMDD format)
    
    Returns:
        JSON string containing fund dividend data
    """
    try:
        df = pro.fund_div(
            ts_code=ts_code,
            ann_date=ann_date,
            start_date=start_date,
            end_date=end_date,
            ex_date=ex_date
        )
        
        if df.empty:
            return "No fund dividend data found for the specified parameters"
        
        return df.to_json(orient='records', indent=2, force_ascii=False)
        
    except Exception as e:
        return f"Error querying fund dividend data: {str(e)}"

@mcp.tool()
def get_fund_portfolio(
    ts_code: str = None,
    symbol: str = None,
    ann_date: str = None,
    start_date: str = None,
    end_date: str = None,
    period: str = None
) -> str:
    """
    Query fund portfolio holdings information.
    
    Args:
        ts_code: Fund code (e.g., '000001.OF')
        symbol: Stock code (e.g., '000001.SZ')
        ann_date: Announcement date (YYYYMMDD format)
        start_date: Start date (YYYYMMDD format)
        end_date: End date (YYYYMMDD format)
        period: Report period (e.g., '20230630')
    
    Returns:
        JSON string containing fund portfolio data
    """
    try:
        df = pro.fund_portfolio(
            ts_code=ts_code,
            symbol=symbol,
            ann_date=ann_date,
            start_date=start_date,
            end_date=end_date,
            period=period
        )
        
        if df.empty:
            return "No fund portfolio data found for the specified parameters"
        
        return df.to_json(orient='records', indent=2, force_ascii=False)
        
    except Exception as e:
        return f"Error querying fund portfolio data: {str(e)}"
