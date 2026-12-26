# Cloud Spend Lens

A small, local command-line tool for turning cloud billing CSV files into monthly cost summaries. It is designed for people who want a quick overview without setting up a billing dashboard.

## What it does

- Groups costs by month and service or provider.
- Keeps currencies separate and uses decimal arithmetic for costs.
- Reports invalid rows with their line numbers.
- Reads a local CSV and prints JSON to the terminal. It makes no network requests.

## Get started

Install Python 3.9 or newer, then open a terminal in this directory. No additional packages are needed.

~~~sh
python cloud_spend_lens.py examples/billing.csv
python cloud_spend_lens.py examples/billing.csv --group-by provider
~~~

On Windows, you can also use `py` in place of `python`.

The example data is fictional. To use your own export, first arrange its columns in this format.

~~~csv
date,provider,service,currency,cost
2026-01-03,Example Cloud,Compute,USD,24.50
~~~

Dates should use YYYY-MM-DD. Currency should be a three-letter code. Negative costs are accepted for credits. Extra columns are ignored. The tool does not convert currencies or directly import provider-specific billing formats.

## Run the tests

~~~sh
python -m unittest discover -s tests -v
~~~

## Contributing

Bug reports and suggestions are welcome. For a useful bug report, include the command and a small fictional CSV that reproduces the issue. Please avoid sharing real billing records in issues.

## License

MIT. See [LICENSE](LICENSE).
