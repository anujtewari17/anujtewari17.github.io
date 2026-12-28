# EV Range Lab

[Compare EVs](https://anujtewari.net/ev-range-lab/#project) · [Browse highway tests](https://anujtewari.net/ev-range-lab/#results) · [Read the analysis](https://anujtewari.net/ev-range-lab/#article)

The site compares published highway results, combined EPA ratings and forecasts at 70 or 75 mph. The test browser contains 154 records from Out of Spec, InsideEVs / State of Charge, and Car and Driver. You can add any number of presets or custom entries to the comparison.

The forecast at 70 mph is the geometric mean of the EPA rating and a battery-and-road-load estimate. The 75 mph forecast adjusts for estimated consumption at the higher speed.

[Article PDF](range.pdf) · [Data and code ZIP](research.zip)

The ZIP includes the editable article, calculator source, data snapshots, and model runs. Follow its README to rebuild the site or reproduce the analysis. Older scripts in this directory support earlier research.

[Bjørn Nyland’s range results](https://anujtewari.net/ev-range-lab/#nyland) · [1,000 km challenges](https://anujtewari.net/ev-range-lab/#challenge) · [Source spreadsheet](https://docs.google.com/spreadsheets/d/1V6ucyFGKWuSQzvI8lMzvvWJHrBS82echMVJH37kwgjE/edit?usp=sharing)

The December 2026 snapshot adds 708 battery EV range results and 247 trip times. For 265 paired 90 and 120 km/h runs, the calculator estimates consumption from both readings as a function of speed squared. These estimates retain the test conditions. The original 154 US records supply the EPA analysis. The ZIP contains the CC0 source workbook, filtered CSVs, and nyland.py to reproduce the comparisons.

## G1 · Highway benchmarks and trip planning

[Plan a charging stop](https://anujtewari.net/ev-range-lab/#plan) · [Log a drive](https://anujtewari.net/ev-range-lab/#log) · [Plot owner drives](https://anujtewari.net/ev-range-lab/#history) · [Winter analysis](winter.html) · [Fixed forecasts](forecast-register.csv)

The original 70 and 75 mph estimates are unchanged. On the 25 outside 70 mph drives, the formula missed by 17.6 miles on average against 22.9 for combined EPA. EPA was closer on 13 drives. Nine reports included a highway-specific range. The comparison is too small to establish an advantage over that benchmark.

The planner shows how speed, wind, air density, terrain, extra cabin power and charge reserves affect one leg. Temperature changes air density alone. Check the actual vehicle’s navigation before choosing a stop. Owner logs and plots run locally. Opening an optional GitHub draft sends its contents to GitHub for review.

The ZIP contains the source, methods, the nine highway citations and the protocol for new tests. Run `python audit/check.py`, `python build.py` and `python smoke.py` from the unpacked folder. The G1 forecast register contains historical configurations. Use the release commit to compare new matched runs.
