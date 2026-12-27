# SPTrails-for-HuskyBikes
Where to ride a fat-tire bike around Saint Paul, MN

**Open the site:** https://artfulmeans.github.io/SPTrails-for-HuskyBikes/

It ranks 29 trails by crew reports, likely melting and the hourly forecast. Status and melting are estimates, so check with the trail crew before you drive.

- `index.html` is the whole page.
- `status.json` holds short summaries of trail crew reports from [Trailbot](https://trailbot.com/trails/morc) and the Three Rivers Park District.
- `weather.json` holds the hourly forecast from the National Weather Service.

- `forecast.py` refreshes the forecast at most once an hour, in one shared copy on the `forecast` branch. Opening the site never contacts the National Weather Service.

Crew reports are refreshed each morning and midday.
