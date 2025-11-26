from datetime import datetime, timedelta

def generate_dates(days: int):
    result = []
    for i in range(days):
        date = datetime.now() - timedelta(days=i)
        result.append(date.strftime("%d.%m.%Y"))
    return result
