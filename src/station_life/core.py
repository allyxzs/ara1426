"""Crew-day, supplies and exercise planning for a space station.

Stated planning factors (simplified, per crew member per day):
water 3.0 L, food 1.8 kg, oxygen 0.84 kg; exercise target 120 min/day.
"""
FACTORS={"water_l":3.0,"food_kg":1.8,"o2_kg":0.84}
EXERCISE_TARGET=120
DEMO_INPUT={"crew":6,"days":30,"exercise_min_per_day":110,
            "supplies":{"water_l":900,"food_kg":420,"o2_kg":260}}
def _num(v,name):
    if not isinstance(v,(int,float)) or isinstance(v,bool): raise ValueError(name+" must be a number")
    return float(v)
def plan(data):
    if not isinstance(data,dict): raise ValueError("input must be a JSON object")
    crew=int(_num(data.get("crew"),"crew")); days=int(_num(data.get("days"),"days"))
    if crew<1 or crew>50: raise ValueError("crew must be 1..50")
    if days<1 or days>2000: raise ValueError("days must be 1..2000")
    ex=_num(data.get("exercise_min_per_day",0),"exercise_min_per_day")
    if ex<0 or ex>600: raise ValueError("exercise_min_per_day must be 0..600")
    sup=data.get("supplies") or {}
    if not isinstance(sup,dict): raise ValueError("supplies must be an object")
    per_resource={}
    for k,f in FACTORS.items():
        have=_num(sup.get(k,0),k)
        if have<0: raise ValueError(k+" must be >= 0")
        daily=crew*f; need=daily*days
        per_resource[k]={"daily_use":round(daily,2),"needed_for_mission":round(need,2),
                         "aboard":have,"days_of_supply":round(have/daily,1) if daily else 0,
                         "margin":round(have-need,2)}
    limiting=min(per_resource,key=lambda k:per_resource[k]["days_of_supply"])
    schedule=[{"block":"sleep","hours":8.5},{"block":"work","hours":6.5},
              {"block":"exercise","hours":round(ex/60,2)},
              {"block":"meals_hygiene","hours":3.0},
              {"block":"personal","hours":round(max(0,24-8.5-6.5-3.0-ex/60),2)}]
    warnings=[]
    if per_resource[limiting]["days_of_supply"]<days: warnings.append("supplies run out before mission end: "+limiting)
    if ex<EXERCISE_TARGET: warnings.append("exercise below 120 min/day target")
    return {"crew":crew,"days":days,"resources":per_resource,"limiting_resource":limiting,
            "limiting_days":per_resource[limiting]["days_of_supply"],
            "exercise_pct":round(100*ex/EXERCISE_TARGET,1),
            "exercise_total_hours":round(ex*days/60,1),
            "schedule":schedule,"warnings":warnings,
            "assumptions":"water 3.0 L, food 1.8 kg, O2 0.84 kg per crew/day; exercise target 120 min/day"}
def demo():
    return {"input":DEMO_INPUT,"result":plan(DEMO_INPUT)}
def chart_svg():
    r=plan(DEMO_INPUT);items=[(k,v["days_of_supply"]) for k,v in r["resources"].items()]
    items.append(("mission days",r["days"]))
    return _svg("Days of supply by resource (demo)",items)
def _svg(title,items):
    mx=max([v for _,v in items]+[1]);rows=[]
    for i,(lab,v) in enumerate(items):
        y=54+i*42;bw=int(430*v/mx)
        rows.append(f'<text x="20" y="{y+17}" fill="#dbeafe" font-size="15">{lab}</text><rect x="190" y="{y}" width="{bw}" height="24" rx="7" fill="#7dd3fc"/><text x="{200+bw}" y="{y+17}" fill="#eef2f7" font-size="15">{v:g}</text>')
    h=70+len(items)*42
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}"><rect width="760" height="{h}" fill="#0b1220"/><text x="20" y="34" fill="#eef2f7" font-size="21" font-family="sans-serif">{title}</text>'+''.join(rows)+'</svg>\n'
