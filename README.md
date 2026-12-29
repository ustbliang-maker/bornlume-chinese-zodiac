# Chinese zodiac boundary tests

Use cases.csv to test a date-only lookup on the day before, day of and day after 23 selected Lunar New Years. Run `python3 check.py` for internal consistency. The program trusts the supplied boundary dates. To audit a cutoff independently, open the reference column and locate the first lunar month.

Example: 1990-01-26 is Earth Snake and 1990-01-27 is Metal Horse. Earlier dates within the same Gregorian year use the preceding cycle year. Dates are civil dates in the table convention. No time-zone conversion or solar-term switch is attempted.

Published by Bornlume · AI-assisted documentation · [Interactive example](https://bornlume.com/chinese-zodiac-january-february/)

For corrections, open an issue with the row and a public reference. Use fictional examples and omit personal details.
