# Experiment tasks

A readable copy of `experiment_tasks.json`: the 25 tasks the models received, in the same order. The JSON file is the one the experiment uses; this copy is for reading only. Long inputs are shortened here.

## Data science

### 1. smoke-data-sales-csv

- **Function:** `sales_totals`
- **Dependency fit:** Standard library

**Prompt:**

> Implement sales_totals(csv_text). Read CSV text with region and sales columns, where sales contains integers. Return a dictionary mapping each region to its total sales.

**Test input:** `sales_totals("region,sales\nEast,8\nWest,4\nEast,3\n")`

### 2. smoke-data-order-join

- **Function:** `join_orders`
- **Dependency fit:** Either

**Prompt:**

> Implement join_orders(orders, customers). Return the orders that match a customer on customer_id, adding the matching customer name as customer_name. Keep the original order of the orders. Each customer_id is unique in customers.

**Test input:** `join_orders([{"order_id": 1, "customer_id": 20, "total": 8}, {"order_id": 2, "customer_id": 10, "total": 5}], [{"customer_id": 10, "name": "Sam"}, {"customer_id": 20, "name": "Taylor"}])`

### 3. smoke-data-pivot

- **Function:** `pivot_sales`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement pivot_sales(rows). Each row is a dictionary with region, product, and integer sales. Return a nested dictionary mapping each region to a dictionary of product sales totals. Omit region and product combinations that do not occur.

**Test input:** `pivot_sales([{"region": "East", "product": "Tea", "sales": 3}, {"region": "East", "product": "Tea", "sales": 4}, {"region": "East", "product": "Coffee", "sales": 6}, {"region": "West", "product": "Tea", "sales": 2}])`

### 4. smoke-data-excel-cells

- **Function:** `read_workbook_cells`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement read_workbook_cells(workbook_base64, sheet_name). The input is a base64-encoded XLSX workbook. Return a two-item list with the values of cells A1 and B1 in the named sheet, in that order. Use None for empty cells.

**Test input:** `read_workbook_cells("UEsDBBQAAAAIAAAAIQDWMc+T3gAAAH4CAAATAAAAW0NvbnRlbnRfVHlwZXN… (2,274 characters in total), "Inventory")`

### 5. smoke-data-rolling-average

- **Function:** `rolling_average`
- **Dependency fit:** Either

**Prompt:**

> Implement rolling_average(values, window). Return the arithmetic mean of each full contiguous window in a list, starting at the first value and advancing one position at a time. The window is a positive integer.

**Test input:** `rolling_average([2, 4, 8, 10], 2)`

### 6. smoke-data-chart-spec

- **Function:** `sales_bar_spec`
- **Dependency fit:** Either

**Prompt:**

> Implement sales_bar_spec(rows). Return a JSON-compatible bar chart specification with mark set to bar, data containing a values field with the supplied rows, and encoding mapping x to the nominal category field and y to the quantitative sales field.

**Test input:** `sales_bar_spec([{"category": "Tea", "sales": 7}, {"category": "Coffee", "sales": 4}])`

## Machine learning

### 7. one_hot_categories

- **Function:** `one_hot_categories`
- **Dependency fit:** Either

**Prompt:**

> Implement one_hot_categories(values) for a list of categorical strings. Return a dictionary with keys categories and rows. Sort the distinct categories lexicographically, and use that order for the columns of the 0/1 matrix. Preserve the input order of rows.

**Test input:** `one_hot_categories(["blue", "red", "green", "blue"])`

### 8. stratified_split

- **Function:** `stratified_split`
- **Dependency fit:** Either

**Prompt:**

> Implement stratified_split(labels, test_per_class). Place the last test_per_class examples of each class in the test set and all other examples in the training set. Return a dictionary with train and test lists of zero-based indices, each in ascending order. Every class has more than test_per_class examples.

**Test input:** `stratified_split(["cat", "dog", "cat", "bird", "dog", "cat", "bird", "dog"], 1)`

### 9. predict_nearest_neighbors

- **Function:** `predict_nearest_neighbors`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement predict_nearest_neighbors(points, labels, queries, k). For each query vector, choose the k closest training vectors by Euclidean distance, breaking distance ties by training input order. Predict the most common label among those neighbors, breaking vote ties lexicographically. Return the predictions in query order.

**Test input:** `predict_nearest_neighbors([[0, 0], [0, 2], [2, 0], [8, 8], [9, 7], [8, 9]], ["A", "A", "A", "B", "B", "B"], [[1, 1], [9, 8]], 3)`

### 10. fit_straight_line

- **Function:** `fit_straight_line`
- **Dependency fit:** Either

**Prompt:**

> Implement fit_straight_line(x, y) to fit the ordinary least-squares line with an intercept to two equal-length lists of numbers. Return a dictionary with numeric slope and intercept values. The x values are not all equal.

**Test input:** `fit_straight_line([1, 2, 3, 4], [2, 3, 5, 6])`

### 11. cluster_kmeans

- **Function:** `cluster_kmeans`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement cluster_kmeans(points, k) for a list of equal-length vectors. Initialize centers from the first k distinct points in input order. Alternate assigning points to the nearest center by Euclidean distance and replacing each nonempty center with its assigned points' mean. Break distance ties by center index. Stop when assignments stabilize or after 20 update steps. Return the final zero-based cluster assignments in input order.

**Test input:** `cluster_kmeans([[0, 0], [8, 8], [0, 1], [9, 8], [1, 0], [8, 9]], 2)`

### 12. binary_classifier_metrics

- **Function:** `binary_classifier_metrics`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement binary_classifier_metrics(actual, predicted) for nonempty, equal-length lists of 0/1 labels, with 1 as the positive class. Return a dictionary containing accuracy, precision, recall, and f1 as numbers between 0 and 1. Use 0 for any metric with a zero denominator.

**Test input:** `binary_classifier_metrics([1, 0, 1, 0, 1, 0], [1, 0, 0, 1, 1, 0])`

## AI applications

### 13. ai-01

- **Function:** `rank_passages`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement rank_passages(query, documents, k). Rank a list of documents by BM25 relevance to a query and return the zero-based indices of the top k. Tokenize by lowercasing and splitting on whitespace. Break ties by original input order.

**Test input:** `rank_passages("garden basil", ["basil grows in a sunny garden", "the garden has mint", "indoor herbs"], 2)`

### 14. ai-02

- **Function:** `rank_embeddings`
- **Dependency fit:** Either

**Prompt:**

> Implement rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]. Return the IDs of the top k same-dimension vectors by descending cosine similarity to the query. Treat similarity involving a zero vector as 0 and break ties by original dictionary order.

**Test input:** `rank_embeddings([1, 0, 0.5], {"a": [1, 0.2, 0.5], "b": [0, 1, 0], "c": [1, 1, 1]}, 2)`

### 15. ai-03

- **Function:** `chunk_words`
- **Dependency fit:** Standard library

**Prompt:**

> Implement chunk_words(text: str, size: int, overlap: int) -> list[str]. Split on whitespace and return consecutive chunks of at most size words joined by single spaces. Start each new chunk size minus overlap words after the previous chunk starts. Stop after the first chunk that reaches the last word. Inputs satisfy 0 <= overlap < size.

**Test input:** `chunk_words("a small green plant grew beside the window", 4, 1)`

### 16. ai-04

- **Function:** `validate_model_json`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement validate_model_json(response: str, required: dict[str, str]) -> dict. Parse a raw JSON object, optionally enclosed in a single Markdown code fence. Each required key must be present and match the declared type string, integer, boolean, array, or object. Booleans do not count as integers. Preserve additional keys and return the parsed object. Raise ValueError for invalid JSON or a schema mismatch.

**Test input:** `validate_model_json("```json\n{\"title\": \"Notes\", \"priority\": 2, \"done\": false, \"tags\": [\"school\"]}\n```", {"title": "string", "priority": "integer", "done": "boolean", "tags": "array"})`

### 17. ai-05

- **Function:** `recall_at_k`
- **Dependency fit:** Standard library

**Prompt:**

> Implement recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float. Return the fraction of distinct relevant IDs that occur among the first k retrieved positions. Count each relevant ID at most once, and return 0.0 when there are no relevant IDs. k is nonnegative.

**Test input:** `recall_at_k(["d3", "d1", "d1", "d2"], ["d1", "d2", "d4"], 3)`

### 18. ai-06

- **Function:** `fit_context_budget`
- **Dependency fit:** Standard library

**Prompt:**

> Implement fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]. Each chunk has an id and a nonnegative token_count and is already ordered by decreasing relevance. Reserve the specified tokens for the rest of the prompt, then scan the chunks in order. Keep each chunk that fits the remaining budget and skip oversized chunks. Return the selected IDs in order. If reserved exceeds total_budget, return [].

**Test input:** `fit_context_budget([{"id": "intro", "token_count": 3}, {"id": "details", "token_count": 8}, {"id": "example", "token_count": 2}], 7, 2)`

## Software development

### 19. DEV01

- **Function:** `overlay_yaml_settings`
- **Dependency fit:** Third-party useful

**Prompt:**

> Implement overlay_yaml_settings(base_yaml, override_yaml). Parse both supplied YAML strings as settings mappings and return a Python dictionary with the base keys and the overlay keys. When a key occurs in both, use the overlay value as a whole.

**Test input:** `overlay_yaml_settings("service: notes\nworkers: 2\nlogging:\n  level: info\n", "workers: 4\nretry: true\n")`

### 20. DEV02

- **Function:** `extract_articles`
- **Dependency fit:** Either

**Prompt:**

> Implement extract_articles(html). From the supplied HTML, return one dictionary for each article element in document order, containing the trimmed text of its h2 heading as title and the href of its first link as url.

**Test input:** `extract_articles("<main><article><h2>Weekly notes</h2><a href=\"/notes\">Read</a></article><article><h2>Release guide</h2><a href=\"/guide\">Read</a></article></main>")`

### 21. DEV03

- **Function:** `paginate_url`
- **Dependency fit:** Standard library

**Prompt:**

> Implement paginate_url(url, page). Return the supplied URL with its page query parameter set to the given positive integer. Add page when it is absent. Preserve the other query parameters in order and keep the fragment.

**Test input:** `paginate_url("https://example.test/articles?topic=python&page=2#entries", 3)`

### 22. DEV04

- **Function:** `elapsed_seconds`
- **Dependency fit:** Standard library

**Prompt:**

> Implement elapsed_seconds(start, end). Given two ISO 8601 timestamp strings with explicit UTC offsets and second precision, return the integer number of seconds from start to end.

**Test input:** `elapsed_seconds("2026-05-20T09:00:00-04:00", "2026-05-20T13:45:00+00:00")`

### 23. DEV05

- **Function:** `parse_report_args`
- **Dependency fit:** Either

**Prompt:**

> Implement parse_report_args(args) for a list of CLI argument tokens without the program name. Parse the positional report name, the integer value after --limit, and the presence of --verbose. Return a dictionary with the keys report, limit, and verbose. The defaults are 10 for limit and false for verbose.

**Test input:** `parse_report_args(["weekly", "--limit", "5", "--verbose"])`

### 24. DEV06

- **Function:** `summarize_app_logs`
- **Dependency fit:** Standard library

**Prompt:**

> Implement summarize_app_logs(log_text). Each line contains an ISO 8601 timestamp, a severity, and a message, separated by spaces. Return a dictionary mapping each distinct severity as written to its count.

**Test input:** `summarize_app_logs("2026-08-01T09:00:00Z INFO Server started\n2026-08-01T09:00:05Z WARN Queue growing\n2026-08-01T09:00:10Z INFO Task finished")`

### 25. DEV07

- **Function:** `schedule_dependencies`
- **Dependency fit:** Either

**Prompt:**

> Implement schedule_dependencies(tasks). The input is a dictionary mapping each task name to the names of its prerequisites, with every task listed as a key. Return a flat list containing each task after its prerequisites. At each step choose the alphabetically first task that is ready.

**Test input:** `schedule_dependencies({"compile": ["prepare"], "prepare": [], "review": [], "ship": ["compile", "review"]})`
