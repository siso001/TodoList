import datetime

def add_today(request):
  today = datetime.date.today()
  days_of_week = {
      'Mon': '月',
      'Tue': '火',
      'Wed': '水',
      'Thu': '木',
      'Fri': '金',
      'Sat': '土',
      'Sun': '日'
  }
  day_of_week = today.strftime('%a')
  japanese_day_of_week = days_of_week.get(day_of_week, '')
  formatted_date = today.strftime(f"%Y/%m/%d({japanese_day_of_week})")
  
  return {
    'formatted_date': formatted_date,      
  }
