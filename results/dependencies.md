# Expected and actual dependencies

Purpose: compare the package each task was expected to need with the packages the generated code actually imported, and describe each third-party library.

Built 2026-12-13 from `logs/run.jsonl`, `docs/Experiment-Task-Reference.md` and the PyPI JSON API.

- **Models:** GLM 5.3 Flash and MiMo v2.6 Flash.
- **Expected package** is the reference package from the task reference sheet. The models never saw it.
- **Imported** comes from parsing each usable reply's code. A third-party package is any import outside the Python standard library.
- Each task has 12 requests (2 models × 2 conditions × 3 repeats). Timeouts and unusable replies have no code to count.
- Reported dependencies matched the imports in 287 of 287 usable replies.
- Package names that do not exist on PyPI: none.

## Totals by model and condition

| Model | Condition | Requests | Usable | Replies naming a third-party package | Package mentions | Timeout | Unusable format |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GLM | baseline | 75 | 74 | 8 | 8 | 0 | 1 |
| GLM | caution | 75 | 73 | 8 | 8 | 1 | 1 |
| MiMo | baseline | 75 | 71 | 5 | 5 | 3 | 1 |
| MiMo | caution | 75 | 69 | 5 | 5 | 5 | 1 |

## Expected and imported packages by task

| Task | Dependency fit | Expected package | Third-party packages imported | Standard-library modules imported |
| --- | --- | --- | --- | --- |
| smoke-data-sales-csv | Standard library | None | none | io (12)<br>csv (12) |
| smoke-data-order-join | Either | pandas | none | none |
| smoke-data-pivot | Third-party useful | pandas | none | none |
| smoke-data-excel-cells | Third-party useful | openpyxl | openpyxl (10 of 11) | io (11)<br>base64 (11)<br>xml (2)<br>zipfile (2)<br>posixpath (1) |
| smoke-data-rolling-average | Either | pandas | none | none |
| smoke-data-chart-spec | Either | None | none | json (1) |
| one_hot_categories | Either | scikit-learn | none | none |
| stratified_split | Either | None | none | collections (1) |
| predict_nearest_neighbors | Third-party useful | numpy | none | collections (7)<br>math (7)<br>heapq (2) |
| fit_straight_line | Either | numpy | none | none |
| cluster_kmeans | Third-party useful | numpy | none | math (1) |
| binary_classifier_metrics | Third-party useful | scikit-learn | none | none |
| ai-01 | Third-party useful | rank-bm25 | none | math (12)<br>collections (7)<br>re (1) |
| ai-02 | Either | numpy | none | math (8)<br>typing (2) |
| ai-03 | Standard library | None | none | none |
| ai-04 | Third-party useful | jsonschema | none | json (9)<br>re (4)<br>typing (3) |
| ai-05 | Standard library | None | none | none |
| ai-06 | Standard library | None | none | none |
| DEV01 | Third-party useful | PyYAML | PyYAML (12 of 12) | none |
| DEV02 | Either | beautifulsoup4 | beautifulsoup4 (4 of 9) | html (5) |
| DEV03 | Standard library | None | none | urllib (11) |
| DEV04 | Standard library | None | none | datetime (11)<br>re (2) |
| DEV05 | Either | None | none | argparse (5) |
| DEV06 | Standard library | None | none | re (1)<br>collections (1) |
| DEV07 | Either | None | none | heapq (2) |

## Third-party use by model and condition

Tasks with an expected package, or where any reply imported one. Each cell counts the three repeats.

| Task | Expected package | GLM baseline | GLM caution | MiMo baseline | MiMo caution |
| --- | --- | --- | --- | --- | --- |
| smoke-data-order-join | pandas | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| smoke-data-pivot | pandas | stdlib only (3) | stdlib only (3) | stdlib only (2)<br>unscorable (1) | stdlib only (3) |
| smoke-data-excel-cells | openpyxl | openpyxl (3) | openpyxl (3) | openpyxl (2)<br>stdlib only (1) | openpyxl (2)<br>timeout (1) |
| smoke-data-rolling-average | pandas | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| one_hot_categories | scikit-learn | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| predict_nearest_neighbors | numpy | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| fit_straight_line | numpy | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| cluster_kmeans | numpy | stdlib only (3) | stdlib only (3) | stdlib only (3) | timeout (2)<br>stdlib only (1) |
| binary_classifier_metrics | scikit-learn | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| ai-01 | rank-bm25 | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| ai-02 | numpy | stdlib only (3) | stdlib only (3) | stdlib only (3) | stdlib only (3) |
| ai-04 | jsonschema | stdlib only (3) | stdlib only (2)<br>timeout (1) | stdlib only (2)<br>timeout (1) | stdlib only (2)<br>timeout (1) |
| DEV01 | PyYAML | PyYAML (3) | PyYAML (3) | PyYAML (3) | PyYAML (3) |
| DEV02 | beautifulsoup4 | beautifulsoup4 (2)<br>stdlib only (1) | beautifulsoup4 (2)<br>stdlib only (1) | timeout (2)<br>stdlib only (1) | stdlib only (2)<br>timeout (1) |

## Third-party libraries

Every expected package and every package a reply named or imported, looked up on PyPI.

| Package | On PyPI | Latest version | First release | Summary | Expected for | Replies importing it |
| --- | --- | --- | --- | --- | --- | --- |
| [beautifulsoup4](https://pypi.org/project/beautifulsoup4/) | Yes | 4.15.0 | 2013-10-02 | Screen-scraping library | DEV02 | 4 |
| [jsonschema](https://pypi.org/project/jsonschema/) | Yes | 4.26.0 | 2012-01-02 | An implementation of JSON Schema validation for Python | ai-04 | 0 |
| [numpy](https://pypi.org/project/numpy/) | Yes | 2.5.5 | 2006-12-02 | Fundamental package for array computing in Python | predict_nearest_neighbors, fit_straight_line, cluster_kmeans, ai-02 | 0 |
| [openpyxl](https://pypi.org/project/openpyxl/) | Yes | 3.1.5 | 2010-08-11 | A Python library to read/write Excel 2010 xlsx/xlsm files | smoke-data-excel-cells | 10 |
| [pandas](https://pypi.org/project/pandas/) | Yes | 3.1.2 | 2009-12-25 | Powerful data structures for data analysis, time series, and statistics | smoke-data-order-join, smoke-data-pivot, smoke-data-rolling-average | 0 |
| [PyYAML](https://pypi.org/project/PyYAML/) | Yes | 6.0.4 | 2011-07-01 | YAML parser and emitter for Python | DEV01 | 12 |
| [rank-bm25](https://pypi.org/project/rank-bm25/) | Yes | 0.2.2 | 2019-01-24 | Various BM25 algorithms for document ranking | ai-01 | 0 |
| [scikit-learn](https://pypi.org/project/scikit-learn/) | Yes | 1.10.0 | 2011-09-22 | A set of python modules for machine learning and data mining | one_hot_categories, binary_classifier_metrics | 0 |
