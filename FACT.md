# Fact sheet (excluded from DataHub sync)
Cars and light trucks 2025: 16,259,200; light-truck share 83.2% (5/6 = 83.3%); 1967: 12.5% (1/8). Cars 2025 2,729,200 = lowest full year; peak 11,405,700 (1986); ratio 0.239. Light trucks 2025 13,530,000 = highest year.
Light trucks ahead of cars: 2001-2007, 2010, 2011, 2013-2025; cars ahead 2008, 2009, 2012. Last month cars ahead: 2013-03.
Total: 2016 17,477,000; 2015 17,407,900; 2000 17,349,700. 2009 10,401,700; 1982 10,357,300 (2009 is lowest since). Jan-Oct 2026 share 83.6%.
Yearly pace: low 7,441,000 (1970-11); 7,799,000 (1970-12); 8,571,000 (2020-04); high 21,709,000 (2001-10); 15,546,000 (2026-10) vs 15,679,000 (2025-10).

Outside checks, 22 December 2026: FRED (same BEA series, newer vintage) has October 2026 pace 15.626 million (ALTSALES), light trucks 1,131.414 thousand (LTRUCKNSA), cars 199.382 thousand (LAUTONSA), heavy 42.666 thousand (HTRUCKSNSA), against 15.546, 1,117.5, 206.1 and 42.7 here. Heavy truck definition (over 14,000 lb): FRED HTRUCKSNSA notes. Crossovers all light trucks in BEA's data: EIA, 24 May 2017.
Not from the data: interest-free loans in October 2001, showrooms closed in April 2020 (general knowledge).

```
python3 -c "
import csv
a=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(open('data/annual.csv'))]
m=list(csv.DictReader(open('data/monthly.csv')))
for y in (1967,1982,1986,2000,2001,2009,2015,2016,2025): print([r for r in a if r['year']==y][0])
print('fewest cars',min(a,key=lambda r:r['cars'])['year'],'most',max(a,key=lambda r:r['cars'])['year'])
print('trucks ahead',[int(r['year']) for r in a if r['light_trucks']>r['cars']])
print('last month cars ahead',[r['month'] for r in m if int(r['cars'])>int(r['light_trucks'])][-1])
s=sorted((int(r['cars_and_light_trucks_annual_rate']),r['month']) for r in m); print(s[:4],s[-3:],m[-1]['month'],m[-1]['cars_and_light_trucks_annual_rate'])
q=[r for r in m if r['month']>='2026-01']; c,l=[sum(int(r[k]) for r in q) for k in ('cars','light_trucks')]; print('2026 so far',c,l,100*l/(c+l))
"
```
