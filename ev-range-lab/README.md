# EV Range Lab

[Read the analysis](https://anujtewari.net/ev-range-lab/) · [Project a vehicle](https://anujtewari.net/ev-range-lab/#project) · [72 validation comparisons](scores.csv)

The offline HTML article includes the fitted model and a chart of the 65 recent drives. This is independent retrospective research using [Out of Spec Studios data](https://outofspecstudios.com/70-mph-range). No affiliation is implied. The widget estimates distance under that test protocol. It is unsuitable for deciding how far to drive before charging.

## Reproduce the study
Download the [original Tableau workbook](https://public.tableau.com/workbooks/OutofSpec70mphrange.twb) as workbook.twb. In a Python 3.12 environment run these commands from this directory.

    python -m pip install -r requirements.txt
    python prepare.py workbook.twb
    python reproduce.py
    python verify.py

The importer checks the original extract digest and stops if the source changes. The site is a frozen snapshot. Running the study regenerates analytical tables locally and leaves the HTML unchanged. Third-party data remains subject to its original terms.

The pretest model uses class, rated miles and pack size. The boost comparison adds temperature and a used indicator. Ridge uses class and temperature. Scale learns a single multiplier. Maker holds out related brands together. Future uses pre-2024 training. Both applies both restrictions. Recent means current or following model year without an explicit used flag. Each scores.csv row compares identical cases. Negative change_pp favors restricted training. The low and high values are descriptive manufacturer bootstrap bounds on that change.

Use intake.csv with intake.py to screen new measurement records locally. Keep individual submissions private.

## Expanded comparison

The article now covers 354 publication records. Run python suv_analysis.py to reproduce the separate 75 mph comparisons from suv75.csv. Each row links to the corresponding Car and Driver review. Family codes group trims across years. The inventory counts published records and can include shared drives. The original 70 mph predictor remains unchanged.
