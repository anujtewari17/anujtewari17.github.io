# EV Range Lab

[Read the article](https://anujtewari.net/ev-range-lab/) · [Compare two EVs](https://anujtewari.net/ev-range-lab/#project) · [PDF](range.pdf) · [Data and code](research.zip)

## Is a 20-mile EV range advantage real?

We studied 154 highway test records, with 61 Out of Spec development drives and separate comparisons on 25 other 70 mph drives and 68 Car and Driver 75 mph drives. The article covers repeatability, weather, the GM and Rivian results, and how well the forecast ranks two vehicles.

The calculator combines the rated distance and a road-load estimate using their geometric mean. It adjusts for energy consumption at 75 mph. It is a reference estimate for comparison, not a guarantee of usable driving distance.

## Reproduce the results

Extract research.zip and follow its README. The archive includes the editable article, frozen data, pair comparisons, variance fits and three analysis bundles with reproduction instructions. For the ranking analysis run python margins.py in the extracted directory with pandas, NumPy and SciPy installed.

The older scripts and sample files in this directory support earlier research. The current article and calculator are self-contained in index.html. The sources are credited in the article and datasets. This is independent research.
