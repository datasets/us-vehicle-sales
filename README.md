About 16.3 million new cars and light trucks were sold in the United States in 2025, and five in six of them were SUVs, pickups or vans. In 1967 it was one in eight. This dataset has US sales of new cars, light trucks and heavy trucks for every month since January 1967, and for every full year.

Updated monthly, after the Bureau of Transportation Statistics refreshes its table (see Upkeep).

## What stands out

- **Car sales are the lowest since at least 1967.** About 2.7 million were sold in 2025, less than a quarter of the 11.4 million sold in 1986, the peak year.
- **Trucks passed cars in 2001.** Cars came back in front in 2008, 2009 and 2012, but light trucks have led every year since 2013. The last month when cars outsold them was March 2013.
- **2016 is still the record year.** About 17.5 million cars and light trucks were sold that year, just ahead of 2015 and 2000.
- **Two deep slumps this century.** Sales dropped to 10.4 million in 2009, the fewest since 1982. In April 2020, as the pandemic closed showrooms, the yearly pace fell to 8.6 million, the lowest since 1970.
- **The fastest pace was in October 2001**, when sales ran at 21.7 million a year, as carmakers offered interest-free loans.

## Data

### data/monthly.csv

One row per month since January 1967. All figures are numbers of vehicles.

- `cars`, `light_trucks`, `heavy_trucks`: vehicles sold that month, as counted, with no seasonal adjustment.
- `cars_and_light_trucks`: the first two added together, the figure usually quoted as "US auto sales".
- `light_truck_share`: light trucks as a share of cars and light trucks, %.
- `cars_annual_rate`, `light_trucks_annual_rate`, `cars_and_light_trucks_annual_rate`, `heavy_trucks_annual_rate`: the month's pace, adjusted for the season and multiplied up to a full year. This is the "SAAR" in the news. Don't add these up over months.

### data/annual.csv

The monthly sales added up, one row for each full year since 1967, with the light-truck share.

## Caveats

- **A crossover counts as a light truck.** The Bureau of Economic Analysis counts every crossover as a light truck, even though most are built on car platforms ([EIA explains](https://www.eia.gov/todayinenergy/detail.php?id=31352)). Fuel-economy rules treat some of them as cars, so shares from the Environmental Protection Agency are different.
- **Light means up to 14,000 pounds** (about 6.4 tonnes) fully loaded; anything above that is a heavy truck.
- **Recent months get revised, and this copy runs a little behind.** The Bureau of Economic Analysis publishes first, so its latest month may not be here yet and its recent figures can differ slightly.
- **The source mislabels the yearly pace.** Its column names say millions, but the values are single vehicles. We checked them against the yearly totals and named the columns afresh. The source also lists April 2023 twice, with the same sales figures; we keep one.

## Source and licence

Source: estimates by the US Bureau of Economic Analysis, published by the US Bureau of Transportation Statistics in [Monthly Transportation Statistics](https://data.bts.gov/Research-and-Statistics/Monthly-Transportation-Statistics/crem-w557), retrieved 22 December 2026. The columns as downloaded are in [`archive/`](https://github.com/datasets/us-vehicle-sales/tree/main/archive).

Licence: US public domain. The Bureau of Transportation Statistics labels the table "Public Domain U.S. Government" and links to [the US government works page](https://www.usa.gov/government-copyright). The Bureau of Economic Analysis says: "Unless stated otherwise, the information posted on this website may be used or reproduced without specific permission" ([copyright answer](https://www.bea.gov/help/faq/147)), and asks to be cited. Totals and shares were calculated by DataHub; neither agency endorses this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/us-vehicle-sales/blob/main/.github/workflows/update.yml) downloads the figures on the 16th and 28th of each month. The build stops if the columns change, a month is missing or blank, a repeated month disagrees with itself, or the yearly pace doesn't match the vehicles sold. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
