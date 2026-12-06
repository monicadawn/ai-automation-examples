"""Estimate automation economics from explicit assumptions; no external calls."""
import csv
import math
import argparse

def assess(row):
    def number(key):
        n=float(row[key])
        if not math.isfinite(n) or n<0: raise ValueError('Invalid '+key)
        return n
    volume=number('monthly_volume')
    minutes=number('minutes_per_item')
    hourly=number('loaded_hourly_cost')
    fraction=number('automation_fraction')
    review=number('review_minutes_per_item')
    monthly=number('monthly_tool_cost')
    setup=number('implementation_cost')
    if fraction>1: raise ValueError('Fraction must be 0 to 1')
    saved=volume*fraction*max(0,minutes-review)/60
    gross=saved*hourly
    net=gross-monthly
    return dict(process=row['process'],monthly_hours_released=round(saved,2),
        monthly_capacity_value=round(gross,2),monthly_net_modeled_value=round(net,2),
        first_year_modeled_value=round(net*12-setup,2),
        payback_months=round(setup/net,2) if net>0 else None,
        review_required=row['risk'].strip().lower()!='low')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); p.add_argument('output')
    a=p.parse_args()
    with open(a.input,encoding='utf-8-sig',newline='') as f:
        rows=[assess(r) for r in csv.DictReader(f)]
    if not rows: raise ValueError('No processes supplied')
    with open(a.output,'x',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
