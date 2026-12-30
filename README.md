# Certificate Calendar

Sort certificate inventory by remaining calendar days. List expired certificates and renewals due within an inclusive planning horizon, using supplied ISO dates.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "today": "2026-05-03",
  "horizon": 10,
  "expires": {
    "portal": "2026-05-13",
    "docs": "2026-05-02",
    "api": "2027-05-03"
  }
}
~~~

## Expected output

~~~json
[
  {
    "service": "docs",
    "days": -1,
    "state": "expired"
  },
  {
    "service": "portal",
    "days": 10,
    "state": "due"
  }
]
~~~

## Second case

For this input

~~~json
{
  "today": "2024-02-28",
  "horizon": 1,
  "expires": {
    "leap": "2024-03-01"
  }
}
~~~

the result is

~~~json
[]
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
