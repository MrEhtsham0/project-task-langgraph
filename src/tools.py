from langchain_core.tools import tool
from src.llm_utils import llm
from datetime import datetime

@tool
def add(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b

@tool
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b


@tool
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    if b == 0:
        return "Error: Division by zero"
    return a / b

@tool
def get_current_time() -> str:
    """Get the current time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@tool
def get_current_date() -> str:
    """Get the current date"""
    return datetime.now().strftime("%Y-%m-%d")


@tool
def get_current_day() -> str:
    """Get the current day of the week"""
    return datetime.now().strftime("%A")
@tool
def get_current_month() -> str:
    """Get the current month"""
    return datetime.now().strftime("%B")
@tool
def get_current_year() -> str:
    """Get the current year"""
    return datetime.now().strftime("%Y")

@tool
def get_current_hour() -> str:
    """Get the current hour"""
    return datetime.now().strftime("%H")
@tool
def get_current_minute() -> str:
    """Get the current minute"""
    return datetime.now().strftime("%M")
@tool
def get_current_second() -> str:
    """Get the current second"""
    return datetime.now().strftime("%S")
@tool
def get_current_day_of_year() -> str:
    """Get the current day of the year"""
    return datetime.now().strftime("%j")
@tool
def get_current_week_of_year() -> str:
    """Get the current week of the year"""
    return datetime.now().strftime("%W")
@tool
def get_current_weekday() -> str:
    """Get the current weekday"""
    return datetime.now().strftime("%w")
@tool
def get_current_weekday_name() -> str:
    """Get the current weekday name"""
    return datetime.now().strftime("%A")
@tool
def get_current_month_name() -> str:
    """Get the current month name"""
    return datetime.now().strftime("%B")
@tool
def get_current_year_name() -> str:
    """Get the current year name"""
    return datetime.now().strftime("%Y")
@tool
def get_current_hour_name() -> str:
    """Get the current hour name"""
    return datetime.now().strftime("%H")
@tool
def get_current_minute_name() -> str:
    """Get the current minute name"""
    return datetime.now().strftime("%M")

tools = [add, subtract, multiply, divide, get_current_time, get_current_date, get_current_day, get_current_month, get_current_year, get_current_hour, get_current_minute, get_current_second, get_current_day_of_year, get_current_week_of_year, get_current_weekday, get_current_weekday_name, get_current_month_name, get_current_year_name, get_current_hour_name, get_current_minute_name]
llm_with_tools = llm.bind_tools(tools)