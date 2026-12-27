# EV Range Lab

[Compare EVs](https://anujtewari.net/ev-range-lab/#project) · [Browse highway tests](https://anujtewari.net/ev-range-lab/#results) · [Read the analysis](https://anujtewari.net/ev-range-lab/#article)

The site compares published highway results, combined EPA ratings and forecasts at 70 or 75 mph. The test browser contains 154 records from Out of Spec, InsideEVs / State of Charge, and Car and Driver. You can add any number of presets or custom entries to the comparison.

The forecast at 70 mph is the geometric mean of the EPA rating and a battery-and-road-load estimate. The 75 mph forecast adjusts for estimated consumption at the higher speed.

[Article PDF](range.pdf) · [Data and code ZIP](research.zip)

The ZIP includes the editable article, calculator source, data snapshots, and model runs. Follow its README to rebuild the site or reproduce the analysis. Older scripts in this directory support earlier research.

[Bjørn Nyland’s range results](https://anujtewari.net/ev-range-lab/#nyland) · [1,000 km challenges](https://anujtewari.net/ev-range-lab/#challenge) · [Source spreadsheet](https://docs.google.com/spreadsheets/d/1V6ucyFGKWuSQzvI8lMzvvWJHrBS82echMVJH37kwgjE/edit?usp=sharing)

The December 2026 snapshot adds 708 battery EV range results and 247 trip times. For 265 paired 90 and 120 km/h runs, the calculator estimates consumption from both readings as a function of speed squared. These estimates retain the test conditions. The original 154 US records supply the EPA analysis. The ZIP contains the CC0 source workbook, filtered CSVs, and nyland.py to reproduce the comparisons.
