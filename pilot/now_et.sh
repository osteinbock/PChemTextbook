python -I -c "import datetime as d;print(d.datetime.now(d.timezone(d.timedelta(hours=-5))).strftime('%Y-%m-%dT%H:%M:%S'))"
