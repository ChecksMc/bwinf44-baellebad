# Bällebad

**44. Bundeswettbewerb Informatik · Round 1 · Junior Task J1**

A school needs enough balls for all pupils attending sports lessons at the same time. This Python submission reads a weekly timetable and reports the largest simultaneous pupil count and its time.

## Approach

The program accumulates class sizes in a grid with five weekdays and 24 hourly slots. Each lesson contributes to the hours from its start time up to its end time, excluding the end hour. Scanning this grid finds the highest total used for the reported result.

## Run

Requires Python 3 and uses only the Python standard library. From the repository root:

```sh
python src/Junioraufgabe1_code.py
```

At `Geben Sie den Pfad zur Datei ein:`, enter:

```text
examples/ball00.txt
```

For this example, the program reports 60 children on Monday at 14:00. More timetables are available as `ball01.txt` through `ball08.txt`, plus `Extra_Beispiel.txt`.

## Contents

- [Source code](src/Junioraufgabe1_code.py)
- [Example inputs](examples/) and [input format](examples/README.txt)
- [Anonymized solution report](docs/solution.pdf), in German

## Archive note

This repository packages the historical submission for browsing and running locally. The source code is preserved unchanged; the documentation has been anonymized. Program prompts and the report are in German.
