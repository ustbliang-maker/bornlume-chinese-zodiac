import csv, datetime
from pathlib import Path
animals='Rat Ox Tiger Rabbit Dragon Snake Horse Goat Monkey Rooster Dog Pig'.split()
with Path(__file__).with_name('cases.csv').open(encoding='utf-8-sig') as f:
    rows=list(csv.DictReader(f))
for row in rows:
    d=datetime.date.fromisoformat(row['civil_date'])
    y=d.year-int(d.isoformat()<row['new_year'])
    assert str(y)==row['cycle_year']
    assert animals[(y-2020)%12]==row['animal']
    assert 'Metal Water Wood Fire Earth'.split()[(y-2020)%10//2]==row['phase']
print(len(rows),'cases OK')
