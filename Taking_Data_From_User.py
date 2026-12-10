"""Collect and validate the data submitted by the existing HTML interface."""
import math
from decimal import Decimal


def taking_data_from_user(payload):
    if not isinstance(payload, dict):
        raise ValueError('Invalid input.')
    time = float(payload['Total_Time'])
    breakout = float(payload['Total_Breakout'])
    money = float(payload['Total_Money'])
    companies = payload['Companies_Data']
    if not math.isfinite(time) or not 1 <= time <= 15 or time*2 != int(time*2):
        raise ValueError('Choose total time from 1 to 15 in 0.5-year steps.')
    if not math.isfinite(breakout) or breakout not in range(1,6):
        raise ValueError('Choose 1 to 5 breakouts.')
    if not math.isfinite(money) or money <= 0:
        raise ValueError('Enter a positive budget in million dollars.')
    if not isinstance(companies, dict) or not 1 <= len(companies) <= 15:
        raise ValueError('Choose 1 to 15 companies.')
    cleaned = {}
    for name, values in companies.items():
        if not isinstance(name, str) or not name.strip() or len(name)>80 or not isinstance(values, list) or len(values)!=3:
            raise ValueError('Invalid company record.')
        f, s, m = map(float, values)
        if not all(map(math.isfinite, (f,s,m))) or not 0<=f<=100 or not 0<=s<=100 or m<0:
            raise ValueError('Invalid company percentages or money.')
        cleaned[name] = [f,s,m]
    if sum(Decimal(str(v[2])) for v in cleaned.values()) != Decimal(str(money)):
        raise ValueError('Allocated money must match total budget.')
    return time, int(breakout), money, cleaned
