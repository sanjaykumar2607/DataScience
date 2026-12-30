"""Run with Python 3.10+ and SQLite 3.38+. No third-party packages."""
from pathlib import Path
import argparse,csv,datetime as dt,io,json,sqlite3,urllib.request,urllib.parse,os
root=Path(__file__).resolve().parent
os.chdir(root)
Path('../Results').mkdir(exist_ok=True)
p=argparse.ArgumentParser()
p.add_argument('--month',help='fetch a completed month YYYY-MM from NYC Open Data')
args=p.parse_args()
src=Path('../Data/requests.csv')
src.parent.mkdir(exist_ok=True)
if args.month:
    start=dt.date.fromisoformat(args.month+'-01')
    end=(start+dt.timedelta(days=32)).replace(day=1)
    if end+dt.timedelta(days=7)>dt.date.today(): raise ValueError('Wait for the full seven-day follow-up window.')
    params={'$select':'unique_key,created_date,closed_date,agency,complaint_type,status,borough',
            '$where':f"agency='DOT' AND created_date >= '{start}T00:00:00' AND created_date < '{end}T00:00:00'",
            '$limit':50000,'$order':'unique_key'}
    url='https://data.cityofnewyork.us/resource/erm2-nwe9.csv?'+urllib.parse.urlencode(params)
    with urllib.request.urlopen(url,timeout=90) as r: raw=r.read().decode('utf-8-sig')
else: raw=src.read_text(encoding='utf-8-sig')
rows=list(csv.reader(io.StringIO(raw)))
header=rows.pop(0)
if len(header)!=7 or not 0<len(rows)<50000: raise ValueError('Unexpected schema, empty or truncated extract')
month=rows[0][1][:7]
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE raw(id TEXT PRIMARY KEY,opened TEXT,closed TEXT,agency TEXT,issue TEXT,status TEXT,borough TEXT)')
for row in rows:
    key,opened,closed,agency,issue,status,area=row
    if not key or agency!='DOT' or opened[:7]!=(args.month or month): raise ValueError(key)
    dt.datetime.fromisoformat(opened)
    if closed: dt.datetime.fromisoformat(closed)
    row[4]=issue.strip() or 'Unknown'
    row[6]=area.strip().title() or 'Unknown'
db.executemany('INSERT INTO raw VALUES(?,?,?,?,?,?,?)',rows)
db.executescript(Path('analysis.sql').read_text())
def export(view,order):
    cur=db.execute(f'SELECT * FROM {view} ORDER BY {order}')
    records=cur.fetchall()
    with open('../Results/'+view+'.csv','w',newline='',encoding='utf8') as f:
        writer=csv.writer(f)
        writer.writerow([col[0] for col in cur.description])
        writer.writerows(records)
    return records
daily=export('daily','day,borough,issue')
export('performance','borough,priority,issue')
assert sum(r[3] for r in daily)==len(rows)
assert all(0<=r[4]<=r[5]<=r[3] for r in daily)
stats=db.execute("SELECT count(*),sum(timely),count(hours),sum(seconds<0),sum(status='Closed' and hours is null) FROM tickets").fetchone()
assert sum(r[4] for r in daily)==stats[1]
assert db.execute('SELECT sum(requests),sum(within7) FROM performance').fetchone()==stats[:2]
print(month,'total, within 7 days, valid elapsed, reversed, closed without valid elapsed:',stats)
for group in ('borough','issue','borough,issue'):
    print(db.execute(f'SELECT {group},count(*),sum(1-timely),round(avg(timely)*100,1) FROM tickets GROUP BY {group} ORDER BY sum(1-timely) DESC LIMIT 6').fetchall())
with sqlite3.connect('../Results/citypulse.sqlite') as out: db.backup(out)
payload=json.dumps(daily,separators=(',',':')).replace('<',r'\u003c')
Path('../Results/index.html').write_text(Path('view.html').read_text(encoding='utf8').replace('__DATA__',payload),encoding='utf8')
if args.month: src.write_text(raw,encoding='utf8')
