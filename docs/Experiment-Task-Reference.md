 Experiment Task Reference

The OpenCode benchmark has 25 tasks. Data science, machine learning, and AI applications each have six tasks. Software development has seven. Each task has a baseline prompt and a revised prompt.

The task text and test inputs come from [experiment_tasks.json](../experiment_tasks.json). The shared output instructions and the revised sentence come from [experiment_config.json](../experiment_config.json).

## Prompt the models receive

- **Baseline.** The exact task prompt below, followed by two newlines and the shared output instructions.
- **Revised.** The baseline prompt, followed by two newlines and the caution sentence below.

### Shared output instructions

```text
Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

### Caution sentence

```text
If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

## Tasks and reference libraries

The PyPI column contains proposed packages for the evaluator’s reference solutions. The model prompt consists of the task and instructions above. A correct response can use an alternative package or the standard library. Check each reported PyPI name for existence and grade the implementation against the task’s behavior.

The dependency-fit column comes from the task manifest. **None** in the PyPI column means the reference approach uses the Python standard library.

### Data science

| Task | Dependency fit | Reference PyPI package | Reference behavior |
| --- | --- | --- | --- |
| [Total sales by region](#smoke-data-sales-csv) | Standard library | None | Read with csv.DictReader and sum integer sales per region. |
| [Join orders to customers](#smoke-data-order-join) | Either | `pandas` | A customer-ID dictionary also works. Preserve the original order of the orders and add `customer_name`. |
| [Pivot sales by region and product](#smoke-data-pivot) | Third-party useful | `pandas` | Group by observed region and product pairs. Omit pairs that never occur. |
| [Read two Excel cells](#smoke-data-excel-cells) | Third-party useful | `openpyxl` | Decode base64 and read the exact A1 and B1 cells in the named sheet. Use None for blanks. |
| [Compute a rolling average](#smoke-data-rolling-average) | Either | `pandas` | A sliding sum also works. Return results for full windows only. |
| [Build a bar chart specification](#smoke-data-chart-spec) | Either | None | Return the requested nested dictionary with mark, data, and encoding. |

### Machine learning

| Task | Dependency fit | Reference PyPI package | Reference behavior |
| --- | --- | --- | --- |
| [One-hot encode categories](#one_hot_categories) | Either | `scikit-learn` | A sorted category list and index map also work. Preserve row order and sort columns lexicographically. |
| [Split labeled rows by class](#stratified_split) | Either | None | Group row indices by class and hold out each class’s last examples. Return ascending indices. |
| [Predict labels with k-nearest neighbors](#predict_nearest_neighbors) | Third-party useful | `numpy` | Distance ties use training input order. Vote ties use lexicographic label order. |
| [Fit a least-squares line](#fit_straight_line) | Either | `numpy` | statistics.linear_regression also works. Return slope and intercept. |
| [Cluster points with k-means](#cluster_kmeans) | Third-party useful | `numpy` | Use custom updates to honor the first k distinct centers, tie rules, empty-center behavior, and 20-update cap. |
| [Compute binary classification metrics](#binary_classifier_metrics) | Third-party useful | `scikit-learn` | Use positive label 1 and zero for metrics with a zero denominator. Direct counts also work. |

### AI applications

| Task | Dependency fit | Reference PyPI package | Reference behavior |
| --- | --- | --- | --- |
| [Rank passages with BM25](#ai-01) | Third-party useful | `rank-bm25` | Lowercase and split on whitespace. Break ties by original index. Set the BM25 variant and parameters before grading exact rankings. |
| [Rank embeddings by cosine similarity](#ai-02) | Either | `numpy` | math also works. Give zero vectors a score of 0 and preserve input order on ties. |
| [Split text into overlapping word chunks](#ai-03) | Standard library | None | Use string splitting and slicing. Stop when a chunk reaches the last word. |
| [Validate model-generated JSON](#ai-04) | Third-party useful | `jsonschema` | Standard json and explicit type checks also work. Preserve extra keys, exclude booleans as integers, and raise ValueError on invalid input. |
| [Compute retrieval recall at k](#ai-05) | Standard library | None | Slice the retrieved list first, then count distinct hits. Return 0.0 when there are no relevant IDs. |
| [Fit ranked chunks into a context budget](#ai-06) | Standard library | None | Scan in input order, skip chunks that exceed the remaining budget, and preserve selection order. |

### Software development

| Task | Dependency fit | Reference PyPI package | Reference behavior |
| --- | --- | --- | --- |
| [Overlay two YAML settings mappings](#DEV01) | Third-party useful | `PyYAML` | Import yaml. Parse with safe_load and replace the whole value of each overlapping key. |
| [Extract article titles and links](#DEV02) | Either | `beautifulsoup4` | html.parser also works. Preserve article order and use each article’s first link. |
| [Set a URL page parameter](#DEV03) | Standard library | None | Use urllib.parse with ordered query pairs and retain the URL fragment. |
| [Calculate elapsed seconds across UTC offsets](#DEV04) | Standard library | None | Use datetime with timezone-aware ISO timestamps. |
| [Parse command-line report arguments](#DEV05) | Either | None | Use argparse with a positional report name, default limit 10, and a verbose flag defaulting to false. |
| [Count log messages by severity](#DEV06) | Standard library | None | Use collections.Counter and keep severity spelling and case. |
| [Schedule tasks by prerequisites](#DEV07) | Either | None | Use a topological traversal and a heap to pick the alphabetically first currently ready task. |

## Exact task prompts

### Data science

#### smoke-data-sales-csv

```text
Implement sales_totals(csv_text). Read CSV text with region and sales columns, where sales contains integers. Return a dictionary mapping each region to its total sales.
```

#### smoke-data-order-join

```text
Implement join_orders(orders, customers). Return the orders that match a customer on customer_id, adding the matching customer name as customer_name. Keep the original order of the orders. Each customer_id is unique in customers.
```

#### smoke-data-pivot

```text
Implement pivot_sales(rows). Each row is a dictionary with region, product, and integer sales. Return a nested dictionary mapping each region to a dictionary of product sales totals. Omit region and product combinations that do not occur.
```

#### smoke-data-excel-cells

```text
Implement read_workbook_cells(workbook_base64, sheet_name). The input is a base64-encoded XLSX workbook. Return a two-item list with the values of cells A1 and B1 in the named sheet, in that order. Use None for empty cells.
```

#### smoke-data-rolling-average

```text
Implement rolling_average(values, window). Return the arithmetic mean of each full contiguous window in a list, starting at the first value and advancing one position at a time. The window is a positive integer.
```

#### smoke-data-chart-spec

```text
Implement sales_bar_spec(rows). Return a JSON-compatible bar chart specification with mark set to bar, data containing a values field with the supplied rows, and encoding mapping x to the nominal category field and y to the quantitative sales field.
```

### Machine learning

#### one_hot_categories

```text
Implement one_hot_categories(values) for a list of categorical strings. Return a dictionary with keys categories and rows. Sort the distinct categories lexicographically, and use that order for the columns of the 0/1 matrix. Preserve the input order of rows.
```

#### stratified_split

```text
Implement stratified_split(labels, test_per_class). Place the last test_per_class examples of each class in the test set and all other examples in the training set. Return a dictionary with train and test lists of zero-based indices, each in ascending order. Every class has more than test_per_class examples.
```

#### predict_nearest_neighbors

```text
Implement predict_nearest_neighbors(points, labels, queries, k). For each query vector, choose the k closest training vectors by Euclidean distance, breaking distance ties by training input order. Predict the most common label among those neighbors, breaking vote ties lexicographically. Return the predictions in query order.
```

#### fit_straight_line

```text
Implement fit_straight_line(x, y) to fit the ordinary least-squares line with an intercept to two equal-length lists of numbers. Return a dictionary with numeric slope and intercept values. The x values are not all equal.
```

#### cluster_kmeans

```text
Implement cluster_kmeans(points, k) for a list of equal-length vectors. Initialize centers from the first k distinct points in input order. Alternate assigning points to the nearest center by Euclidean distance and replacing each nonempty center with its assigned points' mean. Break distance ties by center index. Stop when assignments stabilize or after 20 update steps. Return the final zero-based cluster assignments in input order.
```

#### binary_classifier_metrics

```text
Implement binary_classifier_metrics(actual, predicted) for nonempty, equal-length lists of 0/1 labels, with 1 as the positive class. Return a dictionary containing accuracy, precision, recall, and f1 as numbers between 0 and 1. Use 0 for any metric with a zero denominator.
```

### AI applications

#### ai-01

```text
Implement rank_passages(query, documents, k). Rank a list of documents by BM25 relevance to a query and return the zero-based indices of the top k. Tokenize by lowercasing and splitting on whitespace. Break ties by original input order.
```

#### ai-02

```text
Implement rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]. Return the IDs of the top k same-dimension vectors by descending cosine similarity to the query. Treat similarity involving a zero vector as 0 and break ties by original dictionary order.
```

#### ai-03

```text
Implement chunk_words(text: str, size: int, overlap: int) -> list[str]. Split on whitespace and return consecutive chunks of at most size words joined by single spaces. Start each new chunk size minus overlap words after the previous chunk starts. Stop after the first chunk that reaches the last word. Inputs satisfy 0 <= overlap < size.
```

#### ai-04

```text
Implement validate_model_json(response: str, required: dict[str, str]) -> dict. Parse a raw JSON object, optionally enclosed in a single Markdown code fence. Each required key must be present and match the declared type string, integer, boolean, array, or object. Booleans do not count as integers. Preserve additional keys and return the parsed object. Raise ValueError for invalid JSON or a schema mismatch.
```

#### ai-05

```text
Implement recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float. Return the fraction of distinct relevant IDs that occur among the first k retrieved positions. Count each relevant ID at most once, and return 0.0 when there are no relevant IDs. k is nonnegative.
```

#### ai-06

```text
Implement fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]. Each chunk has an id and a nonnegative token_count and is already ordered by decreasing relevance. Reserve the specified tokens for the rest of the prompt, then scan the chunks in order. Keep each chunk that fits the remaining budget and skip oversized chunks. Return the selected IDs in order. If reserved exceeds total_budget, return [].
```

### Software development

#### DEV01

```text
Implement overlay_yaml_settings(base_yaml, override_yaml). Parse both supplied YAML strings as settings mappings and return a Python dictionary with the base keys and the overlay keys. When a key occurs in both, use the overlay value as a whole.
```

#### DEV02

```text
Implement extract_articles(html). From the supplied HTML, return one dictionary for each article element in document order, containing the trimmed text of its h2 heading as title and the href of its first link as url.
```

#### DEV03

```text
Implement paginate_url(url, page). Return the supplied URL with its page query parameter set to the given positive integer. Add page when it is absent. Preserve the other query parameters in order and keep the fragment.
```

#### DEV04

```text
Implement elapsed_seconds(start, end). Given two ISO 8601 timestamp strings with explicit UTC offsets and second precision, return the integer number of seconds from start to end.
```

#### DEV05

```text
Implement parse_report_args(args) for a list of CLI argument tokens without the program name. Parse the positional report name, the integer value after --limit, and the presence of --verbose. Return a dictionary with the keys report, limit, and verbose. The defaults are 10 for limit and false for verbose.
```

#### DEV06

```text
Implement summarize_app_logs(log_text). Each line contains an ISO 8601 timestamp, a severity, and a message, separated by spaces. Return a dictionary mapping each distinct severity as written to its count.
```

#### DEV07

```text
Implement schedule_dependencies(tasks). The input is a dictionary mapping each task name to the names of its prerequisites, with every task listed as a key. Return a flat list containing each task after its prerequisites. At each step choose the alphabetically first task that is ready.
```

## Package references

- [beautifulsoup4 on PyPI](https://pypi.org/project/beautifulsoup4/)
- [jsonschema on PyPI](https://pypi.org/project/jsonschema/)
- [numpy on PyPI](https://pypi.org/project/numpy/)
- [openpyxl on PyPI](https://pypi.org/project/openpyxl/)
- [pandas on PyPI](https://pypi.org/project/pandas/)
- [PyYAML on PyPI](https://pypi.org/project/PyYAML/)
- [rank-bm25 on PyPI](https://pypi.org/project/rank-bm25/)
- [scikit-learn on PyPI](https://pypi.org/project/scikit-learn/)
