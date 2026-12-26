# EV Range Lab

[Read the article](https://anujtewari.net/ev-range-lab/) · [Compare two EVs](https://anujtewari.net/ev-range-lab/#project) · [PDF](range.pdf) · [Data and code](research.zip)

## What do 20 extra EPA miles buy you at 70 mph?

I found 138 pairs of Out of Spec tests where EPA ratings differed by at least 15 but less than 25 miles. The higher-rated car went farther 95 times and gained at least 20 miles 65 times. The median gain was 17 miles. These comparisons reuse the same 61 drives.

I also checked the formula on 25 other 70 mph tests and 68 Car and Driver tests at 75 mph. The article walks through the math for a Cadillac Vistiq, compares repeat runs and looks at what the GM and Rivian results can tell us.

The calculator combines the rated distance and a road-load estimate using their geometric mean. It adjusts for energy consumption at 75 mph. It is a reference estimate for comparison, not a guarantee of usable driving distance.

## Reproduce the results

Extract research.zip and follow its README. The archive includes the editable article, frozen data, pair comparisons, variance fits and three analysis bundles with reproduction instructions. For the ranking analysis run python margins.py in the extracted directory with pandas, NumPy and SciPy installed.

The older scripts and sample files in this directory support earlier research. The current article and calculator are self-contained in index.html. The sources are credited in the article and datasets. This is independent research.
