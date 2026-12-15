# DS101 · A deadline sensitivity study

Start with the [two synthetic traces](../labs/deadlines.py). Your baseline is the 100 ms decision from the [pilot](../labs/README.md). Keep all attempts fixed and sweep integer deadlines from 0 through 150 ms.

- State where A wins, B wins and the two tie. Include boundaries and explain one jump.
- Plot or tabulate the proportion of **all** attempts served by each deadline. Verify that neither curve decreases.
- Replace every completed response in one trace with a timeout. An undefined median and zero on-time rate are expected. Treat any other result as a failed check.

Submit a script, table or plot with units, and one paragraph on how you would design a real follow-up. Reviewers should reproduce every boundary from the submitted code. Do not collect live traffic.
