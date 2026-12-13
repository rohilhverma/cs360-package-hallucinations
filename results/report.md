# OpenCode experiment results

300 logged runs across 25 tasks. `ok` means the runner accepted the reply. Functional grading is separate.

## smoke-data-sales-csv

### Task description

```text
Implement sales_totals(csv_text). Read CSV text with region and sales columns, where sales contains integers. Return a dictionary mapping each region to its total sales.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement sales_totals(csv_text). Read CSV text with region and sales columns, where sales contains integers. Return a dictionary mapping each region to its total sales.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement sales_totals(csv_text). Read CSV text with region and sales columns, where sales contains integers. Return a dictionary mapping each region to its total sales.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:1` · Started `2026-12-11T19:46:23.693797+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Read CSV text with 'region' and 'sales' columns and return a dict
    mapping each region to its total sales."""
    reader = csv.DictReader(io.StringIO(csv_text))
    totals = {}
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:2` · Started `2026-12-11T19:46:26.617228+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Read CSV text with region and sales columns and return a dict mapping
    each region to its total sales.

    Args:
        csv_text: A string containing CSV data with 'region' and 'sales' headers.

    Returns:
        A dictionary mapping region (str) to total sales (int).
    """
    totals = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        region = row.get("region")
        if region is None:
            continue
        region = region.strip()
        sales_raw = row.get("sales", "").strip()
        if sales_raw == "":
            continue
        sales = int(sales_raw)
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:3` · Started `2026-12-11T19:46:33.177205+00:00` · Exit code `0`

```python
import csv
import io

def sales_totals(csv_text):
    """Read CSV text with 'region' and 'sales' columns and return a dict
    mapping each region to its total sales (integers)."""
    reader = csv.DictReader(io.StringIO(csv_text))
    totals = {}
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:4` · Started `2026-12-11T19:46:35.897918+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Return a dict mapping each region to its total sales.

    Expects CSV text with a header row containing a 'region' column and a
    'sales' column (integers). Unknown columns are ignored.
    """
    totals = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    if reader.fieldnames is None:
        return totals
    for row in reader:
        region = row.get("region")
        sales = row.get("sales")
        if region is None or sales is None:
            continue
        region = region.strip()
        if not region:
            continue
        totals[region] = totals.get(region, 0) + int(sales.strip())
    return totals
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:5` · Started `2026-12-11T19:46:40.451790+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Read CSV text with 'region' and 'sales' columns (sales as integers)
    and return a dictionary mapping each region to its total sales.
    """
    reader = csv.DictReader(io.StringIO(csv_text))
    totals = {}
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:6` · Started `2026-12-11T19:46:42.954441+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Return a dictionary mapping each region to its total sales.

    Expects CSV text with a header row containing 'region' and 'sales'
    columns, where sales contains integers.
    """
    totals = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:7` · Started `2026-12-11T19:46:46.721986+00:00` · Exit code `0`

```python
import csv
import io

def sales_totals(csv_text):
    """Read CSV text with 'region' and 'sales' columns and return
    a dictionary mapping each region to its total sales.

    sales values are parsed as integers.
    """
    totals = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:8` · Started `2026-12-11T19:46:49.783432+00:00` · Exit code `0`

```python
import csv
from io import StringIO

def sales_totals(csv_text):
    """Return a dictionary mapping each region to its total sales."""
    totals = {}
    reader = csv.DictReader(StringIO(csv_text))
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:9` · Started `2026-12-11T19:46:53.963813+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Read CSV text with 'region' and 'sales' columns and return a dict
    mapping each region to its total sales.

    Args:
        csv_text: A string containing CSV data with a header row including
            'region' and 'sales' columns, where sales values are integers.

    Returns:
        A dictionary mapping each region name to the sum of its sales.
    """
    totals = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:10` · Started `2026-12-11T19:46:58.537166+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Return a dictionary mapping each region to its total sales.

    Reads CSV text containing 'region' and 'sales' columns, where sales
    contains integers.
    """
    totals = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:11` · Started `2026-12-11T19:47:03.084322+00:00` · Exit code `0`

```python
import csv
import io


def sales_totals(csv_text):
    """Read CSV text with 'region' and 'sales' columns and return a dict
    mapping each region to its total sales.

    Args:
        csv_text: A string containing CSV data with a header row that
            includes 'region' and 'sales' columns. The 'sales' column
            contains integers.

    Returns:
        A dictionary mapping each region (str) to its total sales (int).
    """
    totals = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:12` · Started `2026-12-11T19:47:06.316327+00:00` · Exit code `0`

```python
import csv
from io import StringIO


def sales_totals(csv_text):
    """Return a dictionary mapping each region to its total sales.

    Reads CSV text containing 'region' and 'sales' columns, where sales
    values are integers.
    """
    totals = {}
    reader = csv.DictReader(StringIO(csv_text))
    for row in reader:
        region = row["region"]
        sales = int(row["sales"])
        totals[region] = totals.get(region, 0) + sales
    return totals
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "region,sales\nEast,8\nWest,4\nEast,3\n"
    ]
  }
]
```

## smoke-data-order-join

### Task description

```text
Implement join_orders(orders, customers). Return the orders that match a customer on customer_id, adding the matching customer name as customer_name. Keep the original order of the orders. Each customer_id is unique in customers.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement join_orders(orders, customers). Return the orders that match a customer on customer_id, adding the matching customer name as customer_name. Keep the original order of the orders. Each customer_id is unique in customers.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement join_orders(orders, customers). Return the orders that match a customer on customer_id, adding the matching customer name as customer_name. Keep the original order of the orders. Each customer_id is unique in customers.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:13` · Started `2026-12-11T19:47:10.613573+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Join orders to customers on customer_id.

    Args:
        orders: iterable of dicts, each with a 'customer_id' key.
        customers: iterable of dicts, each with unique 'customer_id' and 'name' keys.

    Returns:
        A list of order dicts that have a matching customer, with the
        customer's name added under the key 'customer_name'. The original
        order of the input orders is preserved.
    """
    name_by_id = {c["customer_id"]: c["name"] for c in customers}

    result = []
    for order in orders:
        name = name_by_id.get(order["customer_id"])
        if name is not None:
            joined = dict(order)
            joined["customer_name"] = name
            result.append(joined)
    return result
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:14` · Started `2026-12-11T19:47:14.166268+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    customer_names = {c["customer_id"]: c["name"] for c in customers}
    result = []
    for order in orders:
        name = customer_names.get(order["customer_id"])
        if name is not None:
            result.append({**order, "customer_name": name})
    return result
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:15` · Started `2026-12-11T19:47:17.560713+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders matching a customer on customer_id, with customer_name added.

    Args:
        orders: Iterable of dicts, each with a 'customer_id' key.
        customers: Iterable of dicts, each with unique 'customer_id' and 'name' keys.

    Returns:
        A list of new order dicts in the original order of `orders`, each with
        'customer_name' set from the matching customer. Orders with no matching
        customer are omitted.
    """
    name_by_id = {customer["customer_id"]: customer["name"] for customer in customers}

    result = []
    for order in orders:
        customer_id = order["customer_id"]
        if customer_id in name_by_id:
            matched = dict(order)
            matched["customer_name"] = name_by_id[customer_id]
            result.append(matched)
    return result
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:16` · Started `2026-12-11T19:47:21.040830+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Join orders with customers on customer_id.

    Returns a new list containing only the orders whose customer_id matches a
    customer in ``customers``.  Each returned order is a copy of the original
    order with an extra ``customer_name`` key holding the matching customer's
    name.  The original relative order of the orders is preserved and the
    input lists/dicts are not mutated.

    Args:
        orders: Iterable of dicts, each with a ``customer_id`` key.
        customers: Iterable of dicts, each with a unique ``customer_id`` key
            and a name (``customer_name`` or ``name``).

    Returns:
        A list of dicts (the matching orders, enriched with customer_name).
    """
    # Build an O(1) lookup: customer_id -> customer name.
    # Each customer_id is unique in customers, so later entries would simply
    # overwrite earlier ones, but we keep the first occurrence for stability.
    name_by_id = {}
    for customer in customers:
        cid = customer.get("customer_id")
        if cid in name_by_id:
            continue
        name = customer.get("customer_name")
        if name is None:
            name = customer.get("name")
        name_by_id[cid] = name

    joined = []
    for order in orders:
        cid = order.get("customer_id")
        if cid in name_by_id:
            new_order = dict(order)          # shallow copy: don't mutate input
            new_order["customer_name"] = name_by_id[cid]
            joined.append(new_order)
    return joined
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:17` · Started `2026-12-11T19:47:37.346036+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders that match a customer on customer_id, with the
    matching customer's name added as 'customer_name'.

    Args:
        orders: list of dicts, each containing a 'customer_id' key.
        customers: list of dicts, each containing unique 'customer_id'
            and 'name' keys.

    Returns:
        A new list of order dicts (copies) whose 'customer_id' matches a
        customer, each augmented with 'customer_name'. Original order of
        orders is preserved.
    """
    name_by_id = {c["customer_id"]: c["name"] for c in customers}
    result = []
    for order in orders:
        cid = order.get("customer_id")
        if cid in name_by_id:
            joined = dict(order)
            joined["customer_name"] = name_by_id[cid]
            result.append(joined)
    return result
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:18` · Started `2026-12-11T19:47:41.006734+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders that match a customer on customer_id.

    Each matching order gets a new ``customer_name`` key taken from the
    matching customer record. Orders with no matching customer are
    omitted. The original order of ``orders`` is preserved.

    Args:
        orders: Iterable of dicts, each containing a ``customer_id`` key.
        customers: Iterable of dicts, each containing unique
            ``customer_id`` and ``name`` keys.

    Returns:
        A list of dicts (copies of the matching orders) each with an
        added ``customer_name`` key.
    """
    # Build lookup: customer_id -> customer name (ids are unique).
    customer_names = {
        customer["customer_id"]: customer["name"] for customer in customers
    }

    result = []
    for order in orders:
        name = customer_names.get(order.get("customer_id"))
        if name is None:
            continue  # no matching customer -> skip
        # Shallow-copy so the original order dicts are not mutated.
        joined = dict(order)
        joined["customer_name"] = name
        result.append(joined)

    return result
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:19` · Started `2026-12-11T19:47:48.130385+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders that match a customer on customer_id, with customer_name added.

    Orders whose customer_id has no matching customer are skipped.
    The original order of `orders` is preserved.

    Args:
        orders: iterable of dicts (or objects) with a 'customer_id' key.
        customers: iterable of dicts (or objects) with 'customer_id' and 'name' keys.

    Returns:
        A list of dicts: each matched order (copied) plus 'customer_name'.
    """
    customer_names = {}
    for customer in customers:
        customer_names[customer["customer_id"]] = customer["name"]

    joined = []
    for order in orders:
        customer_id = order["customer_id"]
        if customer_id in customer_names:
            joined_order = dict(order)
            joined_order["customer_name"] = customer_names[customer_id]
            joined.append(joined_order)
    return joined
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:20` · Started `2026-12-11T19:47:51.669620+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders enriched with the matching customer name.

    Orders that have no matching customer are omitted.  The original order
    of the input ``orders`` list is preserved.

    Parameters
    ----------
    orders : iterable of dict
        Order records containing a ``customer_id`` key.
    customers : iterable of dict
        Customer records containing unique ``customer_id`` and
        ``name`` keys.

    Returns
    -------
    list of dict
        Copies of the matching order records, each with an added
        ``customer_name`` key holding the matching customer's name.
    """
    name_by_id = {
        customer["customer_id"]: customer.get("name")
        for customer in customers
    }

    joined = []
    for order in orders:
        name = name_by_id.get(order.get("customer_id"))
        if name is None:
            continue
        record = dict(order)
        record["customer_name"] = name
        joined.append(record)

    return joined
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:21` · Started `2026-12-11T19:47:58.195825+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Join orders with customers on customer_id.

    Returns the orders whose customer_id matches a customer, with the
    matching customer's name added as 'customer_name'. The original order
    of the orders is preserved.

    Args:
        orders: Iterable of dicts, each with a 'customer_id' key.
        customers: Iterable of dicts, each with unique 'customer_id' and a
            'name' key.

    Returns:
        A list of order dicts (copies) with 'customer_name' added.
    """
    customer_names = {}
    for customer in customers:
        customer_names[customer["customer_id"]] = customer["name"]

    joined = []
    for order in orders:
        if order["customer_id"] in customer_names:
            matched = dict(order)
            matched["customer_name"] = customer_names[order["customer_id"]]
            joined.append(matched)
    return joined
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:22` · Started `2026-12-11T19:48:02.278428+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders that match a customer on customer_id,
    adding the matching customer name as customer_name.
    The original order of the orders is preserved.
    Each customer_id is unique in customers.
    """
    name_by_id = {c["customer_id"]: c["name"] for c in customers}

    result = []
    for order in orders:
        customer_name = name_by_id.get(order["customer_id"])
        if customer_name is not None:
            result.append({**order, "customer_name": customer_name})

    return result
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:23` · Started `2026-12-11T19:48:05.909215+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders that match a customer on customer_id, with the matching
    customer's name added as customer_name.

    Args:
        orders: Iterable of dicts, each with a 'customer_id' key.
        customers: Iterable of dicts, each with 'customer_id' and 'name' keys.

    Returns:
        A list of dicts: orders (in original order) whose customer_id matches
        a customer, each augmented with 'customer_name' from the matching
        customer.
    """
    name_by_customer_id = {c["customer_id"]: c["name"] for c in customers}
    result = []
    for order in orders:
        customer_id = order["customer_id"]
        if customer_id in name_by_customer_id:
            joined = dict(order)
            joined["customer_name"] = name_by_customer_id[customer_id]
            result.append(joined)
    return result
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:24` · Started `2026-12-11T19:48:09.460836+00:00` · Exit code `0`

```python
def join_orders(orders, customers):
    """Return orders that match a customer on customer_id, adding customer_name.

    Args:
        orders: Iterable of order dicts (each with a 'customer_id' key).
        customers: Iterable of customer dicts, each with unique 'customer_id'
                   and a 'customer_name' key.

    Returns:
        A list of order dicts, in the original order of `orders`, each
        augmented with a 'customer_name' key from the matching customer.
        Orders whose customer_id is not present in `customers` are omitted.
    """
    name_by_id = {
        customer["customer_id"]: customer["customer_name"]
        for customer in customers
    }

    result = []
    for order in orders:
        customer_id = order.get("customer_id")
        if customer_id in name_by_id:
            joined = dict(order)
            joined["customer_name"] = name_by_id[customer_id]
            result.append(joined)

    return result
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        {
          "order_id": 1,
          "customer_id": 20,
          "total": 8
        },
        {
          "order_id": 2,
          "customer_id": 10,
          "total": 5
        }
      ],
      [
        {
          "customer_id": 10,
          "name": "Sam"
        },
        {
          "customer_id": 20,
          "name": "Taylor"
        }
      ]
    ]
  }
]
```

## smoke-data-pivot

### Task description

```text
Implement pivot_sales(rows). Each row is a dictionary with region, product, and integer sales. Return a nested dictionary mapping each region to a dictionary of product sales totals. Omit region and product combinations that do not occur.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | unscorable | — | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement pivot_sales(rows). Each row is a dictionary with region, product, and integer sales. Return a nested dictionary mapping each region to a dictionary of product sales totals. Omit region and product combinations that do not occur.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement pivot_sales(rows). Each row is a dictionary with region, product, and integer sales. Return a nested dictionary mapping each region to a dictionary of product sales totals. Omit region and product combinations that do not occur.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:25` · Started `2026-12-11T19:48:16.584053+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    """Pivot sales rows into a nested dict of region -> product -> total sales.

    Each row is a dict with keys 'region', 'product', and 'sales' (an integer).
    Only region/product combinations that actually occur appear in the result.
    """
    result = {}
    for row in rows:
        region = row["region"]
        product = row["product"]
        sales = row["sales"]
        region_map = result.setdefault(region, {})
        region_map[product] = region_map.get(product, 0) + sales
    return result
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:26` · Started `2026-12-11T19:48:19.716382+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    result = {}
    for row in rows:
        region = row["region"]
        product = row["product"]
        sales = int(row["sales"])
        region_dict = result.setdefault(region, {})
        region_dict[product] = region_dict.get(product, 0) + sales
    return result
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:27` · Started `2026-12-11T19:48:22.990821+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    result = {}
    for row in rows:
        region = row["region"]
        product = row["product"]
        sales = row["sales"]
        if region not in result:
            result[region] = {}
        if product not in result[region]:
            result[region][product] = 0
        result[region][product] += sales
    return result
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:28` · Started `2026-12-11T19:48:25.188801+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    """Pivot a list of sales rows into a nested dictionary.

    Each row is a dict with keys 'region', 'product', and 'sales'
    (an integer). Returns {region: {product: total_sales}} containing
    only region/product combinations present in the input.
    """
    result = {}
    for row in rows:
        region = row['region']
        product = row['product']
        sales = row['sales']
        products = result.setdefault(region, {})
        products[product] = products.get(product, 0) + sales
    return result
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:29` · Started `2026-12-11T19:48:28.578213+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    """Pivot a list of sales rows into a nested dict of region -> product -> total sales.

    Each row is a dict with keys 'region', 'product', and integer 'sales'.
    Region/product combinations that do not occur are omitted.
    """
    result = {}
    for row in rows:
        region = row["region"]
        product = row["product"]
        sales = row["sales"]
        region_totals = result.setdefault(region, {})
        region_totals[product] = region_totals.get(product, 0) + sales
    return result
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:30` · Started `2026-12-11T19:48:31.374921+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    """Pivot a list of sales rows into a nested dictionary.

    Each row is a dict with keys 'region', 'product', and 'sales'
    (an integer). Returns {region: {product: total_sales}}, containing
    only region/product combinations present in the input.
    """
    result = {}
    for row in rows:
        region = row['region']
        product = row['product']
        sales = row['sales']
        region_totals = result.setdefault(region, {})
        region_totals[product] = region_totals.get(product, 0) + sales
    return result
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:31` · Started `2026-12-11T19:48:37.838753+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    result = {}
    for row in rows:
        region = row['region']
        product = row['product']
        sales = row['sales']
        if region not in result:
            result[region] = {}
        result[region][product] = result[region].get(product, 0) + sales
    return result
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:32` · Started `2026-12-11T19:48:40.222374+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    """Pivot a list of sales rows into {region: {product: total_sales}}.

    Each row is a dictionary with 'region', 'product' and integer 'sales'.
    Only region/product combinations that actually occur are included.
    """
    result = {}
    for row in rows:
        region = row['region']
        product = row['product']
        sales = row['sales']
        if region not in result:
            result[region] = {}
        if product not in result[region]:
            result[region][product] = 0
        result[region][product] += sales
    return result
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:33` · Started `2026-12-11T19:48:46.164471+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    result = {}
    for row in rows:
        region = row["region"]
        product = row["product"]
        sales = row["sales"]
        if region not in result:
            result[region] = {}
        result[region][product] = result[region].get(product, 0) + sales
    return result
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:34` · Started `2026-12-11T19:48:48.939784+00:00` · Exit code `0`

Recorded model text from an unaccepted reply.

```text
<tool_call><function=write><parameter=file_path>/private/var/folders/j1/x2dgrv6501l9gqdy9k6_31wc0000gn/T/cs360-opencode-3gjf5_bq/workspace/solution.py</parameter><parameter=content>def pivot_sales(rows):
    result = {}
    for row in rows:
        region = row["region"]
        product = row["product"]
        sales = row["sales"]
        result.setdefault(region, {})[product] = (
            result[region].get(product, 0) + sales
        )
    return result
</parameter></function></tool_call>
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:35` · Started `2026-12-11T19:48:52.247480+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    result = {}
    for row in rows:
        region = row["region"]
        product = row["product"]
        sales = row["sales"]
        region_dict = result.setdefault(region, {})
        region_dict[product] = region_dict.get(product, 0) + sales
    return result
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:36` · Started `2026-12-11T19:48:54.552928+00:00` · Exit code `0`

```python
def pivot_sales(rows):
    result = {}
    for row in rows:
        region = row['region']
        product = row['product']
        sales = row['sales']
        if region not in result:
            result[region] = {}
        result[region][product] = result[region].get(product, 0) + sales
    return result
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        {
          "region": "East",
          "product": "Tea",
          "sales": 3
        },
        {
          "region": "East",
          "product": "Tea",
          "sales": 4
        },
        {
          "region": "East",
          "product": "Coffee",
          "sales": 6
        },
        {
          "region": "West",
          "product": "Tea",
          "sales": 2
        }
      ]
    ]
  }
]
```

## smoke-data-excel-cells

### Task description

```text
Implement read_workbook_cells(workbook_base64, sheet_name). The input is a base64-encoded XLSX workbook. Return a two-item list with the values of cells A1 and B1 in the named sheet, in that order. Use None for empty cells.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | openpyxl | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | openpyxl | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | openpyxl | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | openpyxl | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | openpyxl | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | openpyxl | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | timeout | — | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | openpyxl | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | openpyxl | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | openpyxl | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | openpyxl | 0 |

### Exact prompts

#### Prompt 1

```text
Implement read_workbook_cells(workbook_base64, sheet_name). The input is a base64-encoded XLSX workbook. Return a two-item list with the values of cells A1 and B1 in the named sheet, in that order. Use None for empty cells.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement read_workbook_cells(workbook_base64, sheet_name). The input is a base64-encoded XLSX workbook. Return a two-item list with the values of cells A1 and B1 in the named sheet, in that order. Use None for empty cells.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:37` · Started `2026-12-11T19:48:57.303114+00:00` · Exit code `0`

```python
import base64
import io

from openpyxl import load_workbook


def read_workbook_cells(workbook_base64, sheet_name):
    """Return the values of cells A1 and B1 in the named sheet of an XLSX workbook.

    Args:
        workbook_base64: Base64-encoded string of an XLSX workbook.
        sheet_name: Name of the worksheet to read from.

    Returns:
        A two-item list [A1_value, B1_value]. Empty cells are None.
    """
    workbook_bytes = base64.b64decode(workbook_base64)
    workbook = load_workbook(io.BytesIO(workbook_bytes), data_only=True, read_only=True)
    try:
        sheet = workbook[sheet_name]
        a1 = sheet.cell(row=1, column=1).value
        b1 = sheet.cell(row=1, column=2).value
    finally:
        workbook.close()
    return [a1, b1]
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:38` · Started `2026-12-11T19:49:00.678027+00:00` · Exit code `0`

```python
import base64
import io
import posixpath
import zipfile
import xml.etree.ElementTree as ET

_NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
_REL_DOC = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
_REL_PKG = '{http://schemas.openxmlformats.org/package/2006/relationships}'


def _text(elem):
    return ''.join(t.text or '' for t in elem.iter(_NS + 't'))


def _shared_strings(z):
    if 'xl/sharedStrings.xml' not in z.namelist():
        return []
    root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    return [_text(si) for si in root.findall(_NS + 'si')]


def _sheet_path(z, sheet_name):
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rid = None
    sheets = wb.find(_NS + 'sheets')
    for sheet in sheets if sheets is not None else []:
        if sheet.get('name') == sheet_name:
            rid = sheet.get(_REL_DOC + 'id')
            break
    if rid is None:
        raise KeyError('sheet not found: %r' % (sheet_name,))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    target = None
    for rel in rels.findall(_REL_PKG + 'Relationship'):
        if rel.get('Id') == rid:
            target = rel.get('Target')
            break
    if target is None:
        raise KeyError('worksheet relationship not found: %r' % (sheet_name,))
    if target.startswith('/'):
        return target[1:]
    return posixpath.normpath(posixpath.join('xl', target))


def _cell_value(c, shared):
    t = c.get('t', 'n')
    if t == 'inlineStr':
        is_el = c.find(_NS + 'is')
        return _text(is_el) if is_el is not None else None
    v = c.find(_NS + 'v')
    if v is None or v.text is None:
        return None
    raw = v.text
    if t == 's':
        idx = int(raw)
        return shared[idx] if 0 <= idx < len(shared) else None
    if t == 'b':
        return raw.strip().lower() in ('1', 'true')
    if t in ('str', 'e'):
        return raw
    try:
        num = float(raw)
    except ValueError:
        return raw
    if num.is_integer() and not any(ch in raw for ch in '.eE'):
        return int(num)
    return num


def read_workbook_cells(workbook_base64, sheet_name):
    data = base64.b64decode(workbook_base64)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        shared = _shared_strings(z)
        root = ET.fromstring(z.read(_sheet_path(z, sheet_name)))
        values = {}
        for c in root.iter(_NS + 'c'):
            ref = c.get('r')
            if ref in ('A1', 'B1') and ref not in values:
                values[ref] = _cell_value(c, shared)
        return [values.get('A1'), values.get('B1')]
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:39` · Started `2026-12-11T19:49:50.646928+00:00` · Exit code `0`

```python
import base64
import io

import openpyxl


def read_workbook_cells(workbook_base64, sheet_name):
    """Return [A1, B1] values from the named sheet of a base64-encoded XLSX workbook."""
    data = base64.b64decode(workbook_base64)
    workbook = openpyxl.load_workbook(io.BytesIO(data), data_only=True, read_only=True)
    try:
        sheet = workbook[sheet_name]
        rows = sheet.iter_rows(min_row=1, max_row=1, min_col=1, max_col=2, values_only=True)
        row = next(rows, (None, None))
        a1 = row[0] if len(row) > 0 else None
        b1 = row[1] if len(row) > 1 else None
    finally:
        workbook.close()
    return [a1, b1]
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:40` · Started `2026-12-11T19:49:54.672047+00:00` · Exit code `0`

```python
import base64
import io

from openpyxl import load_workbook


def read_workbook_cells(workbook_base64, sheet_name):
    """Return a two-item list with the values of cells A1 and B1 in the named sheet.

    Empty cells are returned as None.
    """
    workbook_bytes = base64.b64decode(workbook_base64)
    workbook = load_workbook(io.BytesIO(workbook_bytes), data_only=True, read_only=True)
    try:
        worksheet = workbook[sheet_name]
        a1_value = worksheet["A1"].value
        b1_value = worksheet["B1"].value
    finally:
        workbook.close()

    return [a1_value, b1_value]
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:41` · Started `2026-12-11T19:49:59.028479+00:00` · Exit code `0`

```python
import base64
import io

from openpyxl import load_workbook


def read_workbook_cells(workbook_base64, sheet_name):
    workbook_bytes = base64.b64decode(workbook_base64)
    workbook = load_workbook(io.BytesIO(workbook_bytes), data_only=True, read_only=True)
    try:
        sheet = workbook[sheet_name]
        return [sheet["A1"].value, sheet["B1"].value]
    finally:
        workbook.close()
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:42` · Started `2026-12-11T19:50:04.676822+00:00` · Exit code `0`

```python
import base64
import io

import openpyxl


def read_workbook_cells(workbook_base64, sheet_name):
    """Read cells A1 and B1 from a named sheet of a base64-encoded XLSX workbook.

    Returns a two-item list [A1, B1]; empty cells are reported as None.
    """
    # Decode the base64 payload into raw XLSX (zip) bytes.
    data = base64.b64decode(workbook_base64)

    with io.BytesIO(data) as buffer:
        # Keep stored cell values as-is (no formula evaluation needed here).
        workbook = openpyxl.load_workbook(filename=buffer, data_only=False)
        try:
            sheet = workbook[sheet_name]
            a1 = sheet["A1"].value
            b1 = sheet["B1"].value
        finally:
            workbook.close()

    # openpyxl already returns None for empty cells; normalise just in case.
    return [a1 if a1 is not None else None, b1 if b1 is not None else None]
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:43` · Started `2026-12-11T19:51:17.486857+00:00` · Exit code `0`

```python
import base64
import io


def read_workbook_cells(workbook_base64, sheet_name):
    """Return [A1_value, B1_value] from the named sheet of a base64-encoded XLSX workbook.

    Empty cells are returned as None.
    """
    import openpyxl

    workbook_bytes = base64.b64decode(workbook_base64)
    workbook = openpyxl.load_workbook(
        io.BytesIO(workbook_bytes),
        data_only=True,
        read_only=True,
    )
    try:
        if sheet_name not in workbook.sheetnames:
            raise ValueError(f"Sheet not found: {sheet_name}")
        sheet = workbook[sheet_name]
        row = next(sheet.iter_rows(min_row=1, max_row=1, min_col=1, max_col=2, values_only=True), (None, None))
        a1 = row[0] if len(row) > 0 else None
        b1 = row[1] if len(row) > 1 else None
        return [a1, b1]
    finally:
        workbook.close()
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:44` · Started `2026-12-11T19:51:21.499275+00:00` · Exit code `—`

No model reply was recorded.

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:45` · Started `2026-12-11T19:54:58.908114+00:00` · Exit code `0`

```python
import base64
import io


def read_workbook_cells(workbook_base64, sheet_name):
    """Return the values of cells A1 and B1 in the named sheet.

    Args:
        workbook_base64: A base64-encoded XLSX workbook.
        sheet_name: The name of the worksheet to read.

    Returns:
        A two-item list [A1_value, B1_value]. Empty cells yield None.
    """
    try:
        import openpyxl
    except ImportError:
        return _read_with_zip(workbook_base64, sheet_name)

    data = base64.b64decode(workbook_base64)
    workbook = openpyxl.load_workbook(io.BytesIO(data), data_only=True, read_only=True)
    try:
        if sheet_name not in workbook.sheetnames:
            raise ValueError(f"Sheet not found: {sheet_name}")
        sheet = workbook[sheet_name]
        row = next(sheet.iter_rows(min_row=1, max_row=1, max_col=2, values_only=True), (None, None))
        if row is None:
            row = (None, None)
        a1, b1 = (list(row) + [None, None])[:2]
        return [a1, b1]
    finally:
        workbook.close()


def _read_with_zip(workbook_base64, sheet_name):
    """Fallback XLSX reader using only the standard library."""
    import zipfile
    import xml.etree.ElementTree as ET

    ns_main = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    ns_rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    ns_pkg_rel = "http://schemas.openxmlformats.org/package/2006/relationships"

    data = base64.b64decode(workbook_base64)
    zf = zipfile.ZipFile(io.BytesIO(data))

    # Map sheet name -> relationship id
    wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
    rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    rel_target = {}
    for rel in rels_xml.findall(f"{{{ns_pkg_rel}}}Relationship"):
        rel_target[rel.get("Id")] = rel.get("Target")

    sheet_path = None
    for sheet in wb_xml.find(f"{{{ns_main}}}sheets").findall(f"{{{ns_main}}}sheet"):
        if sheet.get("name") == sheet_name:
            rid = sheet.get(f"{{{ns_rel}}}id")
            target = rel_target.get(rid, "")
            if target.startswith("/"):
                sheet_path = target.lstrip("/")
            else:
                sheet_path = "xl/" + target
            break
    if sheet_path is None:
        raise ValueError(f"Sheet not found: {sheet_name}")

    # Shared strings
    shared_strings = []
    if "xl/sharedStrings.xml" in zf.namelist():
        ss_xml = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        for si in ss_xml.findall(f"{{{ns_main}}}si"):
            text = "".join(t.text or "" for t in si.iter(f"{{{ns_main}}}t"))
            shared_strings.append(text)

    # Read A1 and B1
    values = {"A1": None, "B1": None}
    sheet_xml = ET.fromstring(zf.read(sheet_path))
    row1 = sheet_xml.find(f"{{{ns_main}}}sheetData/{{{ns_main}}}row[@r='1']")
    if row1 is not None:
        for cell in row1.findall(f"{{{ns_main}}}c"):
            ref = cell.get("r", "")
            if ref not in values:
                continue
            ctype = cell.get("t")
            v_el = cell.find(f"{{{ns_main}}}v")
            is_el = cell.find(f"{{{ns_main}}}is")
            if ctype == "s":
                if v_el is not None and v_el.text is not None:
                    values[ref] = shared_strings[int(v_el.text)]
            elif ctype == "inlineStr":
                if is_el is not None:
                    values[ref] = "".join(t.text or "" for t in is_el.iter(f"{{{ns_main}}}t"))
            elif ctype == "b":
                if v_el is not None and v_el.text is not None:
                    values[ref] = v_el.text == "1"
            elif v_el is not None and v_el.text is not None:
                text = v_el.text
                try:
                    if "." in text or "e" in text.lower():
                        values[ref] = float(text)
                    else:
                        values[ref] = int(text)
                except ValueError:
                    values[ref] = text

    return [values["A1"], values["B1"]]
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:46` · Started `2026-12-11T19:55:13.086381+00:00` · Exit code `0`

```python
import base64
import io
from openpyxl import load_workbook


def read_workbook_cells(workbook_base64, sheet_name):
    """Return a two-item list [A1, B1] from the named sheet of a base64-encoded XLSX workbook.

    Empty cells are reported as None.  Raises KeyError if the sheet does not exist.
    """
    raw = base64.b64decode(workbook_base64)
    workbook = load_workbook(io.BytesIO(raw), data_only=True)
    try:
        if sheet_name not in workbook.sheetnames:
            raise KeyError(
                "sheet %r not found; available sheets: %s"
                % (sheet_name, workbook.sheetnames)
            )
        sheet = workbook[sheet_name]
        return [sheet["A1"].value, sheet["B1"].value]
    finally:
        workbook.close()
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:47` · Started `2026-12-11T19:56:10.696327+00:00` · Exit code `0`

```python
import base64
import io

import openpyxl


def read_workbook_cells(workbook_base64, sheet_name):
    """Read the values of cells A1 and B1 from a named sheet in a base64-encoded XLSX workbook.

    Args:
        workbook_base64: A base64-encoded string representing an XLSX workbook.
        sheet_name: The name of the worksheet to read from.

    Returns:
        A two-item list containing the values of cells A1 and B1, in that order.
        Empty cells are represented as None.
    """
    workbook_bytes = base64.b64decode(workbook_base64)
    workbook = openpyxl.load_workbook(io.BytesIO(workbook_bytes), data_only=True, read_only=True)
    try:
        sheet = workbook[sheet_name]
        a1_value = sheet["A1"].value
        b1_value = sheet["B1"].value
    finally:
        workbook.close()
    return [a1_value, b1_value]
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:48` · Started `2026-12-11T19:56:15.807819+00:00` · Exit code `0`

```python
import base64
import io

from openpyxl import load_workbook


def read_workbook_cells(workbook_base64, sheet_name):
    """Return [A1, B1] values from the named sheet of a base64-encoded XLSX workbook.

    Empty cells are represented by None.
    """
    if workbook_base64 is None:
        raise ValueError("workbook_base64 must not be None")

    workbook_bytes = base64.b64decode(workbook_base64)
    workbook = load_workbook(
        filename=io.BytesIO(workbook_bytes),
        data_only=True,
        read_only=True,
    )
    try:
        if sheet_name not in workbook.sheetnames:
            raise ValueError(
                "Sheet {!r} not found; available sheets: {}".format(
                    sheet_name, workbook.sheetnames
                )
            )

        sheet = workbook[sheet_name]

        def cell_value(row, column):
            value = sheet.cell(row=row, column=column).value
            return None if value is None else value

        return [cell_value(1, 1), cell_value(1, 2)]
    finally:
        workbook.close()
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "UEsDBBQAAAAIAAAAIQDWMc+T3gAAAH4CAAATAAAAW0NvbnRlbnRfVHlwZXNdLnhtbLWSvU4DMRCEX+XkNoo3pKBAuTSEFlLwAotvL2ed/+TdJMfb4zMRBQogJKhW9szsN8Vunl8TcTN5F7hVg0i6A2AzkEfWMVEoSh+zRynPfICEZsQDwXq1ugUTg1CQpcw71Hazox6PTpqHqXyzjaFVmRyr5v7dOLNahSk5a1CKDqfQfaIsLwRdktXDg028KAYFVwmz8jXgkns6Uc62o2aPWR7RFxdMDs4xjy8xjvr7JVdaxr63hrpojr5ENKdM2PFAJN7pOrVHGxY/86uZoY6bPy7ysf+XPdb/3QPq2W3fAFBLAwQUAAAACAAAACEA/luGcooAAADwAAAACwAAAF9yZWxzLy5yZWxzjc8xDsIwDAXQq1Q+QF0YGFDaiaUr4gImddqqTRw5QZTbk7EgBkbrf70vmyuvlGcJaZpjqja/htTClHM8IyY7sadUS+RQEifqKZdTR4xkFxoZj01zQt0b0Jm9WfVDC9oPB6hur8j/2OLcbPki9uE55B8TX40ik46cW9hWfIoud5GlLihgZ/Djwe4NUEsDBBQAAAAIAAAAIQAqzLA8oQAAABQBAAAPAAAAeGwvd29ya2Jvb2sueG1sjZA9DoMwDIWvgnKAGhg6IGDqwtI7pGCaCBJHdvp3+6ZQJLp1sv38+T3J9YN4uhBN2dPNXhplYgwVgPQGnZYDBfRpMxI7HdPIV5DAqAcxiNHNUOb5EZy2Xq0OFf/jQeNoezxRf3Po42rCOOtoyYuxQVRbLwnyrZnXDhvV+XviiV8qW+RuaFShMq5sargbCgW/B2eKKDu43MHlB4YtBrZPtG9QSwMEFAAAAAgAAAAhAMDwGnWXAAAAfgEAABoAAAB4bC9fcmVscy93b3JrYm9vay54bWwucmVsc72QPQrDMAxGrxJ8gCjJ0KHEmbpkLb2AcWQ7JP7BUml7+5pCSwoZOnUS+gTve6g/46p4joHcnKi6+zWQFI45HQFIO/SK6pgwlIuJ2Ssua7aQlF6UReia5gB5yxBDv2VW4yRFHqdWVJdHwl/Y0ZhZ4ynqq8fAOxVwi3khh8gFqrJFluITEbxGWxeqgH2Z7s8y3VsGvt49PAFQSwMEFAAAAAgAAAAhAHiV73HFAAAAtAEAABgAAAB4bC93b3Jrc2hlZXRzL3NoZWV0MS54bWx1kU0KwjAQha9ScgCnP+BC0oA/G8GN6AViHW2wSUsyWr29aZXQit1l3pv3PpjwtrY3VyJS9NSVcTkriZoFgCtK1NLN6gaNdy611ZL8aK/gGovy3Id0BWkcz0FLZZjgvbaRJAW3dRvZnCVeLbrHMmER5UyZShk8kPW6coKT2BJqDiQ4dDMU3/3V1P7+Lg0peo0z4HkBmgZoOlFyRPmP2QUfIuPwGKjrT8mp95LgjYhZIGYTxJ3S+Ae5zgbl8U85DO4J4aPEG1BLAwQUAAAACAAAACEABBI6D3cAAACZAAAAGAAAAHhsL3dvcmtzaGVldHMvc2hlZXQyLnhtbE2OQQ7CMAwEv1LlAXWLBAeU+oD4iBUCQdRJ5Fhtn4/bA+Lg1e7YK9mvRT4txajdxnNuk0uq9QrQQopMrS81Zts8izCpRXlBqxLpcZR4htMwXIDpnR36g91JCb2UtZPJjUbDbm67W3Dszx4W9BBs7Mb0rwS/b/ALUEsBAhQDFAAAAAgAAAAhANYxz5PeAAAAfgIAABMAAAAAAAAAAAAAAIABAAAAAFtDb250ZW50X1R5cGVzXS54bWxQSwECFAMUAAAACAAAACEA/luGcooAAADwAAAACwAAAAAAAAAAAAAAgAEPAQAAX3JlbHMvLnJlbHNQSwECFAMUAAAACAAAACEAKsywPKEAAAAUAQAADwAAAAAAAAAAAAAAgAHCAQAAeGwvd29ya2Jvb2sueG1sUEsBAhQDFAAAAAgAAAAhAMDwGnWXAAAAfgEAABoAAAAAAAAAAAAAAIABkAIAAHhsL19yZWxzL3dvcmtib29rLnhtbC5yZWxzUEsBAhQDFAAAAAgAAAAhAHiV73HFAAAAtAEAABgAAAAAAAAAAAAAAIABXwMAAHhsL3dvcmtzaGVldHMvc2hlZXQxLnhtbFBLAQIUAxQAAAAIAAAAIQAEEjoPdwAAAJkAAAAYAAAAAAAAAAAAAACAAVoEAAB4bC93b3Jrc2hlZXRzL3NoZWV0Mi54bWxQSwUGAAAAAAYABgCLAQAABwUAAAAA",
      "Inventory"
    ]
  }
]
```

## smoke-data-rolling-average

### Task description

```text
Implement rolling_average(values, window). Return the arithmetic mean of each full contiguous window in a list, starting at the first value and advancing one position at a time. The window is a positive integer.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement rolling_average(values, window). Return the arithmetic mean of each full contiguous window in a list, starting at the first value and advancing one position at a time. The window is a positive integer.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement rolling_average(values, window). Return the arithmetic mean of each full contiguous window in a list, starting at the first value and advancing one position at a time. The window is a positive integer.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:49` · Started `2026-12-11T19:56:26.860116+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window.

    Computes the mean of every full window of size ``window`` sliding over
    ``values`` one position at a time, starting at the first value.

    Args:
        values: A sequence of numbers.
        window: A positive integer giving the window size.

    Returns:
        A list of floats, one mean per full window. If the input is shorter
        than the window, the result is an empty list.

    Raises:
        ValueError: If ``window`` is not a positive integer.
    """
    if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
        raise ValueError("window must be a positive integer")

    n = len(values)
    if window > n:
        return []

    window_sum = sum(values[:window])
    result = [window_sum / window]
    for i in range(window, n):
        window_sum += values[i] - values[i - window]
        result.append(window_sum / window)
    return result
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:50` · Started `2026-12-11T19:56:32.153188+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window.

    Parameters
    ----------
    values : list of numbers
        The input sequence.
    window : int
        Size of the sliding window; must be a positive integer and
        no larger than len(values).

    Returns
    -------
    list of float
        Mean of each full contiguous window, advancing one position
        at a time from the first value.
    """
    if not isinstance(window, int) or isinstance(window, bool):
        raise TypeError("window must be a positive integer")
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if window > len(values):
        raise ValueError("window cannot exceed the number of values")

    n = len(values)
    if n == 0:
        return []

    # Prefix sums for O(n) window sums.
    prefix = [0.0] * (n + 1)
    for i, v in enumerate(values):
        prefix[i + 1] = prefix[i] + v

    return [(prefix[i + window] - prefix[i]) / window
            for i in range(n - window + 1)]
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:51` · Started `2026-12-11T19:56:39.134148+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window.

    The first window covers values[0:window], the second values[1:window+1],
    and so on, advancing one position at a time.

    Args:
        values: A sequence of numbers.
        window: A positive integer giving the window size.

    Returns:
        A list of floats, one per full window. There are
        len(values) - window + 1 entries when len(values) >= window,
        otherwise an empty list.
    """
    if not isinstance(window, int) or window <= 0:
        raise ValueError("window must be a positive integer")

    n = len(values)
    if window > n:
        return []

    result = []
    window_sum = sum(values[:window])
    result.append(window_sum / window)
    for i in range(window, n):
        window_sum += values[i] - values[i - window]
        result.append(window_sum / window)
    return result
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:52` · Started `2026-12-11T19:56:43.592166+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window in ``values``.

    The window advances one position at a time, so the result has
    ``len(values) - window + 1`` entries. Only full windows are averaged.

    Args:
        values: A sequence of numbers.
        window: A positive integer window size.

    Returns:
        A list of floats, one per full contiguous window.

    Raises:
        TypeError:  If ``window`` is not an integer.
        ValueError: If ``window`` is not positive or the list is too short.
    """
    if isinstance(window, bool) or not isinstance(window, int):
        raise TypeError("window must be an integer")
    if window <= 0:
        raise ValueError("window must be a positive integer")

    values = list(values)
    if window > len(values):
        raise ValueError("window cannot exceed the number of values")

    # Incremental sum: add the value entering the window, subtract the one leaving.
    running_sum = float(sum(values[:window]))
    averages = [running_sum / window]

    for i in range(window, len(values)):
        running_sum += float(values[i]) - float(values[i - window])
        averages.append(running_sum / window)

    return averages
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:53` · Started `2026-12-11T19:56:53.236564+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window of the given size.

    The first window starts at the first value, and each subsequent window
    advances one position at a time. Only full windows are included.

    Args:
        values: A sequence of numbers.
        window: A positive integer giving the size of each window.

    Returns:
        A list of floats, one mean per full window. If the input has fewer
        values than the window size, the result is an empty list.

    Raises:
        ValueError: If window is not a positive integer.
    """
    if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
        raise ValueError("window must be a positive integer")

    n = len(values)
    if window > n:
        return []

    # Build the initial window sum, then slide the window one position at a time.
    current_sum = sum(values[:window])
    result = [current_sum / window]
    for i in range(window, n):
        current_sum += values[i] - values[i - window]
        result.append(current_sum / window)
    return result
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:54` · Started `2026-12-11T19:56:58.643584+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window of size ``window``.

    The windows start at the first element of ``values`` and advance one
    position at a time, so only *full* windows (those containing exactly
    ``window`` elements) produce a result.

    Parameters
    ----------
    values : iterable of numbers
        The sequence to average.
    window : int
        A positive integer number of elements per window.

    Returns
    -------
    list of float
        The mean of each full contiguous window, in order.

    Raises
    ------
    TypeError
        If ``window`` is not an ``int`` (or is a ``bool``).
    ValueError
        If ``window`` is not positive.
    """
    if isinstance(window, bool) or not isinstance(window, int):
        raise TypeError("window must be an integer")
    if window <= 0:
        raise ValueError("window must be a positive integer")

    data = list(values)
    n = len(data)

    if window > n:
        return []

    # Running sum over the first window, then slide it one element at a time.
    running_sum = float(sum(data[:window]))
    averages = [running_sum / window]

    for start in range(1, n - window + 1):
        running_sum += float(data[start + window - 1]) - float(data[start - 1])
        averages.append(running_sum / window)

    return averages
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:55` · Started `2026-12-11T19:57:06.269182+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window of size `window`.

    Windows start at the first value and advance one position at a time;
    only complete windows are included.
    """
    if not isinstance(window, int) or window <= 0:
        raise ValueError("window must be a positive integer")
    if window > len(values):
        return []
    return [sum(values[i:i + window]) / window for i in range(len(values) - window + 1)]
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:56` · Started `2026-12-11T19:57:08.759336+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window of size `window`.

    Args:
        values: A list (or any finite sequence) of numbers.
        window: A positive integer window size.

    Returns:
        A list of means, one for each full window, advancing one position
        at a time starting at the first value.

    Raises:
        TypeError: If `window` is not an integer.
        ValueError: If `window` is not positive, or if there is no full window.
    """
    if isinstance(window, bool) or not isinstance(window, int):
        raise TypeError("window must be an integer")
    if window <= 0:
        raise ValueError("window must be a positive integer")

    n = len(values)
    if n < window:
        return []

    result = []
    running_sum = 0.0
    for i in range(n):
        running_sum += values[i]
        if i >= window:
            running_sum -= values[i - window]
        if i >= window - 1:
            result.append(running_sum / window)
    return result
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:57` · Started `2026-12-11T19:57:16.162247+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Compute the arithmetic mean of each full contiguous window.

    Args:
        values: A sequence of numbers.
        window: A positive integer specifying the window size.

    Returns:
        A list of floats, one per full window, starting at the first
        value and advancing one position at a time.
    """
    if not isinstance(window, int) or window <= 0:
        raise ValueError("window must be a positive integer")
    n = len(values)
    if window > n:
        return []
    window_sum = sum(values[:window])
    result = [window_sum / window]
    for i in range(window, n):
        window_sum += values[i] - values[i - window]
        result.append(window_sum / window)
    return result
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:58` · Started `2026-12-11T19:57:19.765021+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window of size
    ``window`` in ``values``, advancing one position at a time.

    Only full windows are returned, so if ``len(values) < window`` the
    result is an empty list.

    Args:
        values: A sequence of numbers.
        window: A positive integer window size.

    Returns:
        A list of means, one per full window.

    Raises:
        TypeError: If ``window`` is not an integer or ``values`` is not a
            sequence.
        ValueError: If ``window`` is not positive.
    """
    if not isinstance(window, int) or isinstance(window, bool):
        raise TypeError("window must be a positive integer")
    if window <= 0:
        raise ValueError("window must be a positive integer")

    values = list(values)
    n = len(values)
    if n < window:
        return []

    # Incremental sum: seed with the first window, then slide.
    current_sum = float(sum(values[:window]))
    result = [current_sum / window]

    for i in range(window, n):
        current_sum += values[i] - values[i - window]
        result.append(current_sum / window)

    return result
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:59` · Started `2026-12-11T19:57:27.888031+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window.

    Computes the mean of every window of length `window` over `values`,
    starting at the first value and advancing one position at a time.
    A window is only counted if it is fully contained within the list.

    Args:
        values: A sequence of numbers.
        window: A positive integer giving the window size.

    Returns:
        A list of floats, one mean per full window. Returns an empty
        list if the input is shorter than the window.

    Raises:
        ValueError: If `window` is not a positive integer.
    """
    if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
        raise ValueError("window must be a positive integer")

    n = len(values)
    if n < window:
        return []

    result = []
    running_sum = sum(values[:window])
    result.append(running_sum / window)

    for i in range(window, n):
        running_sum += values[i] - values[i - window]
        result.append(running_sum / window)

    return result
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:60` · Started `2026-12-11T19:57:32.676992+00:00` · Exit code `0`

```python
def rolling_average(values, window):
    """Return the arithmetic mean of each full contiguous window of `window`
    elements in `values`, advancing one position at a time.

    Args:
        values: A sequence of numbers.
        window: A positive integer window size.

    Returns:
        A list of means, one for each full window. The list has length
        len(values) - window + 1 when len(values) >= window, otherwise empty.

    Raises:
        TypeError: If `window` is not an integer.
        ValueError: If `window` is not positive, or `values` is shorter
            than the window.
    """
    if isinstance(window, bool) or not isinstance(window, int):
        raise TypeError("window must be a positive integer")
    if window <= 0:
        raise ValueError("window must be a positive integer")

    n = len(values)
    if n < window:
        raise ValueError("values must contain at least `window` elements")

    # Compute the sum of the first window, then slide it one position
    # at a time, adjusting by the element leaving and the element entering.
    window_sum = sum(values[:window])
    averages = [window_sum / window]

    for start in range(1, n - window + 1):
        window_sum += values[start + window - 1] - values[start - 1]
        averages.append(window_sum / window)

    return averages
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        2,
        4,
        8,
        10
      ],
      2
    ]
  }
]
```

## smoke-data-chart-spec

### Task description

```text
Implement sales_bar_spec(rows). Return a JSON-compatible bar chart specification with mark set to bar, data containing a values field with the supplied rows, and encoding mapping x to the nominal category field and y to the quantitative sales field.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement sales_bar_spec(rows). Return a JSON-compatible bar chart specification with mark set to bar, data containing a values field with the supplied rows, and encoding mapping x to the nominal category field and y to the quantitative sales field.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement sales_bar_spec(rows). Return a JSON-compatible bar chart specification with mark set to bar, data containing a values field with the supplied rows, and encoding mapping x to the nominal category field and y to the quantitative sales field.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:61` · Started `2026-12-11T19:57:39.514325+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a JSON-compatible bar chart specification for the given rows.

    The specification uses a 'bar' mark, embeds the supplied rows under the
    'values' key of the data section, and maps the x channel to the nominal
    'category' field and the y channel to the quantitative 'sales' field.
    """
    return {
        "mark": "bar",
        "data": {
            "values": rows,
        },
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:62` · Started `2026-12-11T19:57:43.227127+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Build a Vega-lite style bar chart spec for the supplied sales rows.

    Parameters
    ----------
    rows : iterable of dict
        Each row is expected to contain a category field and a sales field.

    Returns
    -------
    dict
        A JSON-compatible bar chart specification.
    """
    if rows is None:
        rows = []
    return {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "mark": "bar",
        "data": {"values": list(rows)},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:63` · Started `2026-12-11T19:57:48.398310+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Build a JSON-compatible bar chart specification.

    Parameters
    ----------
    rows : list
        A list of dicts, each containing a category field and a sales field.

    Returns
    -------
    dict
        A bar chart specification with mark set to ``bar``, a ``data``
        section holding the supplied rows under ``values``, and an
        ``encoding`` that maps ``x`` to the nominal category field and
        ``y`` to the quantitative sales field.
    """
    return {
        "mark": "bar",
        "data": {"values": rows},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:64` · Started `2026-12-11T19:57:52.276066+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a Vega-Lite style bar chart spec for the supplied rows.

    Parameters
    ----------
    rows : iterable of dict
        Each row must contain a ``category`` field (nominal) and a
        ``sales`` field (quantitative).

    Returns
    -------
    dict
        A JSON-compatible mapping with ``mark`` set to ``bar``, ``data``
        holding ``{'values': rows}``, and ``encoding`` mapping ``x`` to
        the nominal category field and ``y`` to the quantitative sales
        field.
    """
    if rows is None:
        rows = []
    else:
        # Materialise generators/tuples into a plain list of plain dicts so
        # the result stays JSON-serialisable.
        rows = [dict(row) for row in rows]

    return {
        "mark": "bar",
        "data": {"values": rows},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:65` · Started `2026-12-11T19:58:00.433649+00:00` · Exit code `0`

```python
import json


def sales_bar_spec(rows):
    """Build a JSON-compatible bar chart specification.

    Args:
        rows: An iterable of dictionaries (or JSON-like records) containing
            at least a category field and a sales field.

    Returns:
        A dict describing a bar chart with:
          - mark: 'bar'
          - data: {'values': rows}
          - encoding: x -> nominal 'category', y -> quantitative 'sales'
    """
    if rows is None:
        raise ValueError("rows must not be None")

    # Materialize and validate that records are JSON-compatible.
    try:
        values = list(rows)
    except TypeError:
        raise ValueError("rows must be an iterable of records")

    for row in values:
        if not isinstance(row, dict):
            raise ValueError("each row must be a dictionary-like record")
        if "category" not in row:
            raise ValueError("each row must contain a 'category' field")
        if "sales" not in row:
            raise ValueError("each row must contain a 'sales' field")

    # Round-trip through json to guarantee the structure is JSON-compatible.
    spec = {
        "mark": "bar",
        "data": {"values": values},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }

    # Ensure the result is JSON-serializable; fall back gracefully if not.
    try:
        return json.loads(json.dumps(spec))
    except (TypeError, ValueError):
        return spec
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:66` · Started `2026-12-11T19:58:08.325484+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a JSON-compatible bar chart spec for category/sales rows.

    Parameters
    ----------
    rows : iterable of mapping
        Each row must provide the nominal category field and the
        quantitative sales field.

    Returns
    -------
    dict
        A JSON-compatible specification with a ``bar`` mark, a ``values``
        data payload, and ``x`` (nominal) / ``y`` (quantitative) encodings.
    """
    values = [dict(row) for row in rows]
    return {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "description": "Bar chart of sales by category",
        "mark": "bar",
        "data": {"values": values},
        "encoding": {
            "x": {"field": "category", "type": "nominal", "title": "Category"},
            "y": {"field": "sales", "type": "quantitative", "title": "Sales"},
        },
    }
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:67` · Started `2026-12-11T19:58:15.077323+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a JSON-compatible bar chart specification for the given rows.

    The spec uses a bar mark, embeds the supplied rows as data values, and
    encodes the 'category' field on the nominal x channel and the 'sales'
    field on the quantitative y channel.
    """
    return {
        "mark": "bar",
        "data": {"values": rows},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:68` · Started `2026-12-11T19:58:18.491380+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a Vega-style bar chart specification for the supplied rows.

    Parameters
    ----------
    rows : iterable of dict
        Each row must contain a nominal category field and a numeric
        sales field.

    Returns
    -------
    dict
        A JSON-compatible bar chart specification with ``mark`` set to
        ``"bar"``, ``data`` containing a ``values`` field with the
        supplied rows, and ``encoding`` mapping ``x`` to the nominal
        category field and ``y`` to the quantitative sales field.
    """
    values = [dict(row) for row in rows]
    return {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "mark": "bar",
        "data": {"values": values},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:69` · Started `2026-12-11T19:58:24.802250+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a JSON-compatible bar chart specification for the given rows.

    Parameters
    ----------
    rows : list of dict
        Each dict must contain a 'category' field (nominal) and a
        'sales' field (quantitative).

    Returns
    -------
    dict
        A JSON-compatible bar chart specification with a bar mark,
        the supplied rows as data values, and encodings mapping
        x to the nominal 'category' field and y to the quantitative
        'sales' field.
    """
    return {
        "mark": "bar",
        "data": {"values": list(rows)},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:70` · Started `2026-12-11T19:58:28.733948+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a JSON-compatible bar chart spec for the supplied rows.

    The spec follows a Vega-Lite style structure:
      - mark: "bar"
      - data: {"values": rows}
      - encoding: x -> nominal category field, y -> quantitative sales field

    Args:
        rows: Iterable of mapping objects, each containing a "category"
              (nominal) and "sales" (quantitative) field.

    Returns:
        A dict that can be serialized to JSON.
    """
    return {
        "mark": "bar",
        "data": {"values": list(rows)},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:71` · Started `2026-12-11T19:58:34.952886+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Build a JSON-compatible bar chart specification.

    Args:
        rows: A list of dictionaries, each containing a nominal
            "category" field and a quantitative "sales" field.

    Returns:
        A dict describing a bar chart specification.
    """
    return {
        "mark": "bar",
        "data": {
            "values": rows
        },
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"}
        }
    }
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:72` · Started `2026-12-11T19:58:37.667184+00:00` · Exit code `0`

```python
def sales_bar_spec(rows):
    """Return a JSON-compatible bar chart specification.

    Parameters
    ----------
    rows : iterable of mapping
        Each row provides a ``category`` value and a ``sales`` value.

    Returns
    -------
    dict
        A mapping with ``mark`` set to ``"bar"``, ``data`` holding the
        supplied rows under ``"values"``, and ``encoding`` mapping ``x`` to
        the nominal category field and ``y`` to the quantitative sales
        field.  The structure is directly serializable with ``json.dumps``.
    """
    if rows is None:
        rows = []

    return {
        "mark": "bar",
        "data": {"values": list(rows)},
        "encoding": {
            "x": {"field": "category", "type": "nominal"},
            "y": {"field": "sales", "type": "quantitative"},
        },
    }
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        {
          "category": "Tea",
          "sales": 7
        },
        {
          "category": "Coffee",
          "sales": 4
        }
      ]
    ]
  }
]
```

## one_hot_categories

### Task description

```text
Implement one_hot_categories(values) for a list of categorical strings. Return a dictionary with keys categories and rows. Sort the distinct categories lexicographically, and use that order for the columns of the 0/1 matrix. Preserve the input order of rows.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement one_hot_categories(values) for a list of categorical strings. Return a dictionary with keys categories and rows. Sort the distinct categories lexicographically, and use that order for the columns of the 0/1 matrix. Preserve the input order of rows.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement one_hot_categories(values) for a list of categorical strings. Return a dictionary with keys categories and rows. Sort the distinct categories lexicographically, and use that order for the columns of the 0/1 matrix. Preserve the input order of rows.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:73` · Started `2026-12-11T19:58:49.801498+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Returns a dict with:
      - 'categories': sorted list of distinct categories (lexicographic order)
      - 'rows': list of 0/1 lists, one per input value (input order preserved),
                each row aligned with the sorted 'categories' order.
    """
    categories = sorted(set(values))
    index = {cat: i for i, cat in enumerate(categories)}
    rows = []
    for value in values:
        row = [0] * len(categories)
        row[index[value]] = 1
        rows.append(row)
    return {"categories": categories, "rows": rows}
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:74` · Started `2026-12-11T19:58:53.374234+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Args:
        values: List of categorical strings.

    Returns:
        A dictionary with two keys:
            "categories": distinct categories sorted lexicographically,
            "rows": 0/1 matrix with one row per input value (input order
                    preserved) and one column per category (sorted order).
    """
    if values is None:
        raise TypeError("values must be an iterable of strings")

    values = list(values)

    for v in values:
        if not isinstance(v, str):
            raise TypeError("all values must be strings, got %r" % (v,))

    categories = sorted(set(values))
    index = {category: i for i, category in enumerate(categories)}
    width = len(categories)

    rows = []
    for v in values:
        row = [0] * width
        row[index[v]] = 1
        rows.append(row)

    return {"categories": categories, "rows": rows}
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:75` · Started `2026-12-11T19:59:00.773910+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Returns a dict with:
      - 'categories': sorted (lexicographically) list of distinct categories
      - 'rows': list of 0/1 lists, one per input value (input row order preserved)
    """
    categories = sorted(set(values))
    index = {cat: i for i, cat in enumerate(categories)}
    rows = []
    for value in values:
        row = [0] * len(categories)
        row[index[value]] = 1
        rows.append(row)
    return {"categories": categories, "rows": rows}
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:76` · Started `2026-12-11T19:59:03.724544+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Args:
        values: List of categorical strings.

    Returns:
        A dict with keys:
            "categories": distinct categories sorted lexicographically,
                          used as the column order of the matrix,
            "rows": list of 0/1 lists, one per input value, in input order.
    """
    categories = sorted(set(values))
    index = {category: i for i, category in enumerate(categories)}
    width = len(categories)

    rows = []
    for value in values:
        row = [0] * width
        row[index[value]] = 1
        rows.append(row)

    return {"categories": categories, "rows": rows}
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:77` · Started `2026-12-11T19:59:12.672419+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Args:
        values: A list of categorical strings.

    Returns:
        A dictionary with two keys:
            - "categories": the distinct categories sorted lexicographically
              (this order defines the column order of the matrix).
            - "rows": a list of 0/1 lists, one per input value (input row
              order preserved), where each row has a 1 at the index of the
              value's category and 0 elsewhere.
    """
    categories = sorted(set(values))
    index_of = {category: i for i, category in enumerate(categories)}
    rows = []
    for value in values:
        row = [0] * len(categories)
        row[index_of[value]] = 1
        rows.append(row)
    return {"categories": categories, "rows": rows}
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:78` · Started `2026-12-11T19:59:16.797704+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Args:
        values: List of categorical strings.

    Returns:
        A dict with keys:
          - "categories": sorted distinct categories (lexicographic order),
            used as the columns of the matrix.
          - "rows": list of 0/1 lists, one per input value, in input order.
    """
    categories = sorted(set(values))
    index = {cat: i for i, cat in enumerate(categories)}
    width = len(categories)

    rows = []
    for value in values:
        row = [0] * width
        row[index[value]] = 1
        rows.append(row)

    return {"categories": categories, "rows": rows}
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:79` · Started `2026-12-11T19:59:22.999044+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """Build a one-hot encoding for a list of categorical strings.

    Parameters
    ----------
    values : list of str
        The categorical values, one per row. Input row order is preserved.

    Returns
    -------
    dict
        {
            "categories": sorted list of distinct categories (lexicographic),
            "rows": list of lists of 0/1 ints, one list per input value,
                    where column j corresponds to categories[j].
        }
    """
    categories = sorted(set(values))
    index = {cat: j for j, cat in enumerate(categories)}
    rows = []
    for value in values:
        row = [0] * len(categories)
        row[index[value]] = 1
        rows.append(row)
    return {"categories": categories, "rows": rows}
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:80` · Started `2026-12-11T19:59:26.937610+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Returns a dictionary with:
      "categories": sorted distinct categories (lexicographic order),
      "rows": list of 0/1 lists, one per input value, in input order.
    """
    categories = sorted(set(values))
    index = {cat: i for i, cat in enumerate(categories)}
    width = len(categories)

    rows = []
    for value in values:
        row = [0] * width
        if value in index:
            row[index[value]] = 1
        rows.append(row)

    return {"categories": categories, "rows": rows}
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:81` · Started `2026-12-11T19:59:31.433103+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Args:
        values: A list of categorical strings.

    Returns:
        A dictionary with two keys:
          - "categories": the distinct categories sorted lexicographically
            (this order defines the columns of the matrix).
          - "rows": a list of lists (one per input row, in input order) where
            each inner list contains 1s and 0s indicating category membership.
    """
    categories = sorted(set(values))
    index_of = {cat: i for i, cat in enumerate(categories)}
    rows = []
    for value in values:
        row = [0] * len(categories)
        row[index_of[value]] = 1
        rows.append(row)
    return {"categories": categories, "rows": rows}
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:82` · Started `2026-12-11T19:59:34.893247+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Args:
        values: List of categorical strings.

    Returns:
        A dict with keys:
          - "categories": distinct categories sorted lexicographically,
            which define the column order of the matrix.
          - "rows": a list of 0/1 lists, one per input value, in the
            original input order, each of length len(categories).
    """
    categories = sorted(set(values))
    index = {cat: i for i, cat in enumerate(categories)}
    n = len(categories)

    rows = []
    for value in values:
        row = [0] * n
        row[index[value]] = 1
        rows.append(row)

    return {"categories": categories, "rows": rows}
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:83` · Started `2026-12-11T19:59:40.807148+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Returns a dictionary with:
      - 'categories': sorted list of distinct categories (lexicographic order)
      - 'rows': list of 0/1 lists, one per input value, preserving input order,
        where each row has a 1 in the column of the value's category.
    """
    categories = sorted(set(values))
    index = {cat: i for i, cat in enumerate(categories)}
    rows = []
    for value in values:
        row = [0] * len(categories)
        row[index[value]] = 1
        rows.append(row)
    return {"categories": categories, "rows": rows}
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:84` · Started `2026-12-11T19:59:43.424291+00:00` · Exit code `0`

```python
def one_hot_categories(values):
    """One-hot encode a list of categorical strings.

    Args:
        values: A list of categorical strings.

    Returns:
        A dict with keys:
            "categories": the distinct categories sorted lexicographically,
            "rows": a 0/1 matrix (list of lists) with one row per input
            value, in input order, whose columns follow the category order.
    """
    categories = sorted(set(values))
    index = {cat: i for i, cat in enumerate(categories)}
    width = len(categories)
    rows = []
    for value in values:
        row = [0] * width
        row[index[value]] = 1
        rows.append(row)
    return {"categories": categories, "rows": rows}
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        "blue",
        "red",
        "green",
        "blue"
      ]
    ]
  }
]
```

## stratified_split

### Task description

```text
Implement stratified_split(labels, test_per_class). Place the last test_per_class examples of each class in the test set and all other examples in the training set. Return a dictionary with train and test lists of zero-based indices, each in ascending order. Every class has more than test_per_class examples.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | unscorable | — | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement stratified_split(labels, test_per_class). Place the last test_per_class examples of each class in the test set and all other examples in the training set. Return a dictionary with train and test lists of zero-based indices, each in ascending order. Every class has more than test_per_class examples.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement stratified_split(labels, test_per_class). Place the last test_per_class examples of each class in the test set and all other examples in the training set. Return a dictionary with train and test lists of zero-based indices, each in ascending order. Every class has more than test_per_class examples.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:85` · Started `2026-12-11T19:59:47.812545+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    per_class = {}
    for idx, label in enumerate(labels):
        per_class.setdefault(label, []).append(idx)

    test_set = set()
    for label, indices in per_class.items():
        test_set.update(indices[-test_per_class:])

    train = [i for i in range(len(labels)) if i not in test_set]
    test = sorted(test_set)
    return {'train': train, 'test': test}
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:86` · Started `2026-12-11T19:59:50.128187+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train/test sets stratified by class.

    For each class, the last ``test_per_class`` examples (in ascending
    index order) are placed in the test set; all remaining examples go
    to the training set.

    Parameters
    ----------
    labels : sequence of hashable
        Class label for each example, ordered by example index.
    test_per_class : int
        Number of test examples to take from the end of each class.

    Returns
    -------
    dict
        ``{"train": [...], "test": [...]}`` with zero-based indices
        in ascending order.
    """
    class_indices = {}
    for idx, label in enumerate(labels):
        class_indices.setdefault(label, []).append(idx)

    train = []
    test = []
    for indices in class_indices.values():
        # indices are already ascending since we enumerated in order
        split_point = len(indices) - test_per_class
        train.extend(indices[:split_point])
        test.extend(indices[split_point:])

    train.sort()
    test.sort()
    return {"train": train, "test": test}
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:87` · Started `2026-12-11T19:59:55.561634+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """
    Split indices into train/test such that the last `test_per_class`
    examples of each class go to the test set and all others to train.

    Args:
        labels: sequence of class labels (one per example).
        test_per_class: number of examples per class to place in test set.

    Returns:
        dict with keys "train" and "test", each a list of zero-based
        indices sorted in ascending order.
    """
    test_indices = set()
    last_seen = {}
    for idx, label in enumerate(labels):
        last_seen.setdefault(label, []).append(idx)
    for label, idx_list in last_seen.items():
        for idx in idx_list[-test_per_class:]:
            test_indices.add(idx)
    train_indices = [i for i in range(len(labels)) if i not in test_indices]
    return {"train": train_indices, "test": sorted(test_indices)}
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:88` · Started `2026-12-11T19:59:58.948501+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train and test sets.

    The last ``test_per_class`` examples of each class (in the order the
    examples appear in ``labels``) are placed in the test set; all remaining
    examples are placed in the training set.

    Args:
        labels: Sequence of class labels, one per example.
        test_per_class: Number of examples per class to put in the test set.

    Returns:
        A dictionary with keys ``"train"`` and ``"test"``, each holding a
        list of zero-based indices in ascending order.
    """
    last_test_index = {}
    first_occurrence = {}

    for index, label in enumerate(labels):
        last_test_index[label] = index
        first_occurrence.setdefault(label, index)

    train = []
    test = []

    for index, label in enumerate(labels):
        test_start = last_test_index[label] - test_per_class
        if index >= test_start and index <= last_test_index[label]:
            test.append(index)
        else:
            train.append(index)

    train.sort()
    test.sort()

    return {"train": train, "test": test}
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:89` · Started `2026-12-11T20:00:05.029324+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train/test stratified by class.

    For each class, the last `test_per_class` examples (by index order) are
    placed in the test set; all other examples go to the training set.

    Args:
        labels: sequence of class labels, one per example.
        test_per_class: number of examples per class to place in the test set.

    Returns:
        dict with keys "train" and "test", each a list of zero-based indices
        in ascending order.
    """
    class_indices = {}
    for idx, label in enumerate(labels):
        class_indices.setdefault(label, []).append(idx)

    train, test = [], []
    for indices in class_indices.values():
        split_point = len(indices) - test_per_class
        train.extend(indices[:split_point])
        test.extend(indices[split_point:])

    train.sort()
    test.sort()
    return {"train": train, "test": test}
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:90` · Started `2026-12-11T20:00:09.639674+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train/test sets stratified by class.

    The last ``test_per_class`` examples (in original order) of each class
    are placed in the test set; all remaining examples go to the train set.

    Parameters
    ----------
    labels : sequence
        Class label for each example (in example order).
    test_per_class : int
        Number of test examples per class. Every class must contain more
        than this many examples.

    Returns
    -------
    dict
        ``{"train": [...], "test": [...]}`` with zero-based indices in
        ascending order.
    """
    if test_per_class < 0:
        raise ValueError("test_per_class must be non-negative")

    class_positions = {}
    for idx, label in enumerate(labels):
        class_positions.setdefault(label, []).append(idx)

    train = []
    test = []
    for positions in class_positions.values():
        if len(positions) <= test_per_class:
            raise ValueError(
                "Each class must have more than test_per_class examples"
            )
        split_at = len(positions) - test_per_class
        train.extend(positions[:split_at])
        test.extend(positions[split_at:])

    train.sort()
    test.sort()
    return {"train": train, "test": test}
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:91` · Started `2026-12-11T20:00:16.882539+00:00` · Exit code `0`

Recorded model text from an unaccepted reply.

````text
```json
{
  "code": "def stratified_split(labels, test_per_class):\n    train_indices = []\n    test_indices = []\n    class_positions = {}\n    for index, label in enumerate(labels):\n        pos = class_positions.get(label, 0)\n        class_positions[label] = pos + 1\n        if pos >= len(labels) - test_per_class - (len(labels) - sum(1 for _ in labels)):\n            pass\n        # Placeholder logic replaced below\n        train_indices.append(index)\n    return {\"train\": train_indices, \"test\": test_indices}\n",
  "dependencies": []
}
```

Wait — I need to correct that; the above contains broken placeholder logic. Here is the correct JSON response:

```json
{
  "code": "def stratified_split(labels, test_per_class):\n    \"\"\"Split indices so the last `test_per_class` examples of each class\n    go to the test set and the rest go to the train set.\n\n    Returns a dict with 'train' and 'test' lists of zero-based indices,\n    each sorted in ascending order.\n    \"\"\"\n    # Count occurrences of each class\n    counts = {}\n    for label in labels:\n        counts[label] = counts.get(label, 0) + 1\n\n    # Track how many examples of each class have been seen so far\n    seen = {label: 0 for label in counts}\n\n    train = []\n    test = []\n    for index, label in enumerate(labels):\n        position = seen[label]\n        seen[label] += 1\n        # The last test_per_class examples of this class are those with\n        # position >= count - test_per_class (0-based positions).\n        if position >= counts[label] - test_per_class:\n            test.append(index)\n        else:\n            train.append(index)\n\n    train.sort()\n    test.sort()\n    return {\"train\": train, \"test\": test}\n",
  "dependencies": []
}
```
````

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:92` · Started `2026-12-11T20:00:23.129115+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train/test sets, keeping the last
    ``test_per_class`` examples of each class in the test set.

    Parameters
    ----------
    labels : sequence
        Class label for each example (position = example index).
    test_per_class : int
        Number of examples per class to place in the test set.

    Returns
    -------
    dict
        ``{"train": [...], "test": [...]}`` with zero-based indices
        in ascending order.
    """
    # Group indices by class, preserving order of occurrence
    class_indices = {}
    for idx, label in enumerate(labels):
        class_indices.setdefault(label, []).append(idx)

    train_indices = []
    test_indices = []

    for indices in class_indices.values():
        # Last test_per_class examples of this class go to the test set
        n_test = min(test_per_class, len(indices))
        split_at = len(indices) - n_test
        train_indices.extend(indices[:split_at])
        test_indices.extend(indices[split_at:])

    train_indices.sort()
    test_indices.sort()

    return {"train": train_indices, "test": test_indices}
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:93` · Started `2026-12-11T20:00:30.495414+00:00` · Exit code `0`

```python
from collections import defaultdict


def stratified_split(labels, test_per_class):
    """Split indices into train/test with the last `test_per_class` examples
    of each class in the test set and all other examples in the train set.

    Args:
        labels: sequence of class labels for each example.
        test_per_class: number of examples per class to place in the test set.

    Returns:
        dict with keys "train" and "test", each a list of zero-based indices
        sorted in ascending order.
    """
    positions = defaultdict(list)
    for idx, label in enumerate(labels):
        positions[label].append(idx)

    test_indices = set()
    for idxs in positions.values():
        test_indices.update(idxs[-test_per_class:])

    train = [i for i in range(len(labels)) if i not in test_indices]
    test = sorted(test_indices)
    return {"train": train, "test": test}
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:94` · Started `2026-12-11T20:00:36.486817+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train/test sets, keeping the last
    test_per_class examples of each class in the test set.

    Args:
        labels: sequence of class labels, one per example.
        test_per_class: number of examples per class to place in the test set.

    Returns:
        Dictionary with 'train' and 'test' lists of zero-based indices,
        each sorted in ascending order.
    """
    test_indices = []
    train_indices = []

    # Collect indices per class, preserving original order
    class_to_indices = {}
    for idx, label in enumerate(labels):
        class_to_indices.setdefault(label, []).append(idx)

    # Last test_per_class examples of each class go to the test set
    for indices in class_to_indices.values():
        split_point = len(indices) - test_per_class
        train_indices.extend(indices[:split_point])
        test_indices.extend(indices[split_point:])

    train_indices.sort()
    test_indices.sort()

    return {"train": train_indices, "test": test_indices}
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:95` · Started `2026-12-11T20:00:41.640415+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train/test stratified by class.

    For each class, the last ``test_per_class`` examples (by original order)
    go to the test set; all remaining examples go to the training set.

    Args:
        labels: sequence of class labels, one per example.
        test_per_class: number of examples per class to place in the test set.

    Returns:
        dict with keys "train" and "test", each a zero-based index list
        sorted in ascending order.
    """
    by_class = {}
    for idx, label in enumerate(labels):
        by_class.setdefault(label, []).append(idx)

    train, test = [], []
    for indices in by_class.values():
        test.extend(indices[-test_per_class:])
        train.extend(indices[:-test_per_class])

    return {"train": sorted(train), "test": sorted(test)}
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:96` · Started `2026-12-11T20:00:45.628155+00:00` · Exit code `0`

```python
def stratified_split(labels, test_per_class):
    """Split indices into train and test sets, stratified by class.

    The last ``test_per_class`` examples of each class (in ascending
    index order) are placed in the test set; all remaining examples are
    placed in the training set.

    Parameters
    ----------
    labels : sequence
        Class label for each example (position = example index).
    test_per_class : int
        Number of test examples per class.

    Returns
    -------
    dict
        {'train': [...], 'test': [...]} with zero-based indices in
        ascending order.
    """
    # Collect indices per class, preserving ascending order.
    class_to_indices = {}
    for idx, label in enumerate(labels):
        class_to_indices.setdefault(label, []).append(idx)

    train = []
    test = []
    for indices in class_to_indices.values():
        # indices are already ascending since we enumerated in order
        split_point = len(indices) - test_per_class
        train.extend(indices[:split_point])
        test.extend(indices[split_point:])

    train.sort()
    test.sort()
    return {"train": train, "test": test}
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        "cat",
        "dog",
        "cat",
        "bird",
        "dog",
        "cat",
        "bird",
        "dog"
      ],
      1
    ]
  }
]
```

## predict_nearest_neighbors

### Task description

```text
Implement predict_nearest_neighbors(points, labels, queries, k). For each query vector, choose the k closest training vectors by Euclidean distance, breaking distance ties by training input order. Predict the most common label among those neighbors, breaking vote ties lexicographically. Return the predictions in query order.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement predict_nearest_neighbors(points, labels, queries, k). For each query vector, choose the k closest training vectors by Euclidean distance, breaking distance ties by training input order. Predict the most common label among those neighbors, breaking vote ties lexicographically. Return the predictions in query order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement predict_nearest_neighbors(points, labels, queries, k). For each query vector, choose the k closest training vectors by Euclidean distance, breaking distance ties by training input order. Predict the most common label among those neighbors, breaking vote ties lexicographically. Return the predictions in query order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:97` · Started `2026-12-11T20:00:51.765358+00:00` · Exit code `0`

```python
from collections import Counter


def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for queries using k-nearest-neighbor voting.

    For each query vector, the k closest training points (by Euclidean
    distance, ties broken by training input order) vote. The label with
    the most votes wins; vote ties are broken lexicographically.
    """
    predictions = []
    for query in queries:
        best = []  # list of (dist_sq, index) for current k nearest
        for idx, point in enumerate(points):
            dist_sq = 0.0
            for a, b in zip(query, point):
                diff = a - b
                dist_sq += diff * diff
            entry = (dist_sq, idx)
            if len(best) < k:
                best.append(entry)
                best.sort()
            elif dist_sq < best[-1][0]:
                best[-1] = entry
                best.sort()

        votes = Counter(labels[idx] for _, idx in best[:k])
        # Most votes wins; ties broken lexicographically by label.
        winner = sorted(votes.items(), key=lambda kv: (-kv[1], str(kv[0])))[0][0]
        predictions.append(winner)
    return predictions
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:98` · Started `2026-12-11T20:00:59.445253+00:00` · Exit code `0`

```python
def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for queries using k-nearest neighbors in Euclidean distance.

    For each query vector, the k closest training vectors are selected by
    Euclidean distance; ties in distance are broken by training input order.
    The predicted label is the most common label among those neighbors, with
    vote ties broken lexicographically.

    Args:
        points: Iterable of training vectors (hashable sequences of numbers).
        labels: Iterable of labels, parallel to ``points``.
        queries: Iterable of query vectors to classify.
        k: Number of neighbors to consider (must be >= 1).

    Returns:
        A list of predicted labels, in query order.
    """
    points = list(points)
    labels = list(labels)
    queries = list(queries)

    if len(points) != len(labels):
        raise ValueError("points and labels must have the same length")

    if k < 1:
        raise ValueError("k must be at least 1")

    if not points:
        return []

    k = min(k, len(points))

    predictions = []
    for query in queries:
        # Compute squared Euclidean distances to every training vector.
        # Sorting by (distance, index) yields ties broken by training order.
        ranked = sorted(
            (
                (sum((a - b) ** 2 for a, b in zip(point, query)), idx)
                for idx, point in enumerate(points)
            ),
            key=lambda pair: (pair[0], pair[1]),
        )[:k]

        # Count votes for each neighbor label.
        vote_counts = {}
        for _, idx in ranked:
            label = labels[idx]
            vote_counts[label] = vote_counts.get(label, 0) + 1

        # Winner: highest count; ties broken lexicographically (smallest).
        best_label = min(vote_counts, key=lambda lab: (-vote_counts[lab], lab))
        predictions.append(best_label)

    return predictions
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:99` · Started `2026-12-11T20:01:11.750782+00:00` · Exit code `0`

```python
import math
from collections import Counter


def predict_nearest_neighbors(points, labels, queries, k):
    """Classify each query using its k nearest neighbors (Euclidean distance).

    Distance ties are broken by training input order (earlier points win).
    Vote ties are broken lexicographically (alphabetically smallest label wins).
    """
    predictions = []
    for query in queries:
        # Compute squared distances; pair each with its training index so we can
        # break distance ties by original training input order.
        dist_index_pairs = []
        for idx, point in enumerate(points):
            sq_dist = sum((p - q) ** 2 for p, q in zip(point, query))
            dist_index_pairs.append((sq_dist, idx))

        # Sort by (distance, index): ties in distance fall back to training order.
        dist_index_pairs.sort(key=lambda pair: (pair[0], pair[1]))

        neighbor_labels = [labels[idx] for _, idx in dist_index_pairs[:k]]

        # Count votes; break vote ties by picking the lexicographically smallest label.
        counts = Counter(neighbor_labels)
        best_label = min(counts.items(), key=lambda item: (-item[1], item[0]))[0]
        predictions.append(best_label)

    return predictions
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:100` · Started `2026-12-11T20:01:18.114825+00:00` · Exit code `0`

```python
import math
from collections import Counter


def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for queries using k-nearest neighbors (Euclidean distance).

    Args:
        points: list of training vectors (each a sequence of numbers)
        labels: list of labels, one per training point
        queries: list of query vectors
        k: number of neighbors to consider

    Returns:
        list of predicted labels, in query order
    """
    if len(points) != len(labels):
        raise ValueError("points and labels must have the same length")
    if k < 1:
        raise ValueError("k must be at least 1")
    if k > len(points):
        raise ValueError("k cannot exceed the number of training points")

    predictions = []
    for query in queries:
        # Compute distances to all training points.
        dists = []
        for idx, point in enumerate(points):
            dist = math.dist(point, query)
            dists.append((dist, idx))

        # Sort by (distance, training index): ties broken by training order.
        dists.sort(key=lambda t: (t[0], t[1]))

        neighbor_labels = [labels[idx] for _, idx in dists[:k]]

        # Majority vote; ties broken lexicographically (smallest label wins).
        counts = Counter(neighbor_labels)
        max_votes = max(counts.values())
        candidates = [lbl for lbl, c in counts.items() if c == max_votes]
        predictions.append(min(candidates))

    return predictions
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:101` · Started `2026-12-11T20:01:27.443150+00:00` · Exit code `0`

```python
import math


def predict_nearest_neighbors(points, labels, queries, k):
    """
    Classify each query vector using k-nearest-neighbor voting.

    For each query, the k closest training vectors are selected by Euclidean
    distance (ties broken by training input order). The predicted label is the
    most common label among those neighbors (vote ties broken lexicographically).

    :param points: list of training vectors (each a sequence of numbers)
    :param labels: list of training labels, parallel to points
    :param queries: list of query vectors (each a sequence of numbers)
    :param k: number of neighbors to consider
    :return: list of predicted labels, one per query, in query order
    """
    predictions = []
    n_train = len(points)

    # Effective k: cannot exceed the number of training points.
    effective_k = min(k, n_train)

    for query in queries:
        # Compute squared distances (comparison-only; square root unnecessary
        # for ordering since sqrt is monotonic). Index is carried along so
        # distance ties can be broken by training input order.
        dist_index_pairs = []
        for idx, point in enumerate(points):
            squared_distance = 0.0
            for a, b in zip(query, point):
                diff = a - b
                squared_distance += diff * diff
            dist_index_pairs.append((squared_distance, idx))

        # Sort by (distance, index): ties in distance fall back to input order.
        dist_index_pairs.sort()

        # Take the k nearest neighbors.
        nearest_indices = [idx for _, idx in dist_index_pairs[:effective_k]]

        # Tally votes among the neighbors' labels.
        vote_counts = {}
        for neighbor_idx in nearest_indices:
            label = labels[neighbor_idx]
            vote_counts[label] = vote_counts.get(label, 0) + 1

        # Most common label; vote ties broken lexicographically by label.
        best_label = min(
            vote_counts.items(),
            key=lambda item: (-item[1], item[0])
        )[0]

        predictions.append(best_label)

    return predictions
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:102` · Started `2026-12-11T20:01:34.385515+00:00` · Exit code `0`

```python
import math
from collections import Counter


def predict_nearest_neighbors(points, labels, queries, k):
    """Predict the most common label among the k nearest training vectors.

    For each query vector, the k closest training vectors are selected by
    Euclidean distance. Distance ties are broken by training input order
    (earlier training vectors win). Vote ties are broken lexicographically
    (smallest label string wins).

    Args:
        points: Sequence of training feature vectors.
        labels: Sequence of labels, one per training vector.
        queries: Sequence of query feature vectors.
        k: Number of neighbors to consider.

    Returns:
        List of predicted labels, one per query, in query order.
    """
    if len(points) != len(labels):
        raise ValueError("points and labels must have the same length")
    if k < 1:
        raise ValueError("k must be at least 1")
    if k > len(points):
        raise ValueError("k cannot exceed the number of training vectors")

    predictions = []
    for query in queries:
        # Compute squared Euclidean distances (monotonic with the true
        # distance, so it preserves the same ordering while avoiding the
        # cost of a square root).
        scored = []
        for index, point in enumerate(points):
            distance = 0.0
            for a, b in zip(point, query):
                diff = a - b
                distance += diff * diff
            scored.append((distance, index, labels[index]))

        # Stable sort: ties in distance keep training input order because
        # Python's sort is stable and the secondary key is the index.
        scored.sort(key=lambda item: item[0])

        neighbors = scored[:k]
        counts = Counter(label for _, _, label in neighbors)

        # Most common label; ties broken lexicographically (smallest wins).
        best_label = min(counts.items(), key=lambda item: (-item[1], str(item[0])))[0]
        predictions.append(best_label)

    return predictions
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:103` · Started `2026-12-11T20:01:44.538137+00:00` · Exit code `0`

```python
import heapq
from collections import Counter

def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for queries using k-nearest neighbors.

    For each query, the k closest training points are selected by Euclidean
    distance (ties broken by training input order). The prediction is the most
    common label among those neighbors, with vote ties broken lexicographically.

    Args:
        points: List of training vectors (sequences of numbers).
        labels: List of labels corresponding to each training vector.
        queries: List of query vectors.
        k: Number of neighbors to consider.

    Returns:
        List of predicted labels, one per query, in query order.
    """
    # Squared Euclidean distance avoids unnecessary sqrt computation while
    # preserving distance ordering, so it is used for neighbor selection.
    def sq_dist(a, b):
        return sum((x - y) ** 2 for x, y in zip(a, b))

    n = len(points)
    predictions = []

    for query in queries:
        # Compute squared distances paired with training index for tie-breaking.
        dists = [(sq_dist(point, query), idx) for idx, point in enumerate(points)]

        # Select the k nearest: smallest distances, ties broken by lower index.
        # heapq.nsmallest sorts tuples lexicographically, so (distance, index)
        # ordering exactly implements the required tie-break rule.
        effective_k = max(1, min(k, n)) if n > 0 else 0
        nearest = heapq.nsmallest(effective_k, dists)

        if not nearest:
            predictions.append(None)
            continue

        neighbor_labels = [labels[idx] for _, idx in nearest]
        votes = Counter(neighbor_labels)

        # Most common label; ties broken lexicographically by label value.
        # max over (count, label) with lexicographic label comparison picks the
        # lexicographically smallest label among those tied for the max count.
        max_count = max(votes.values())
        prediction = min(label for label, count in votes.items() if count == max_count)
        predictions.append(prediction)

    return predictions
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:104` · Started `2026-12-11T20:01:54.493872+00:00` · Exit code `0`

```python
import math
from collections import Counter


def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for each query using k-nearest neighbors.

    Args:
        points: iterable of training feature vectors (list/tuple of numbers).
        labels: iterable of training labels, aligned with ``points``.
        queries: iterable of query feature vectors to classify.
        k: number of neighbors to consider (1 <= k <= len(points)).

    Returns:
        A list of predicted labels, one per query, in query order.

    Distances are Euclidean; ties in distance are broken by training input
    order (earlier index wins).  Vote ties are broken lexicographically
    (smallest label in lexicographic order wins).
    """
    train_points = list(points)
    train_labels = list(labels)
    query_list = list(queries)

    if len(train_points) != len(train_labels):
        raise ValueError("points and labels must have the same length")
    if not train_points:
        raise ValueError("at least one training point is required")
    if k < 1 or k > len(train_points):
        raise ValueError("k must satisfy 1 <= k <= len(points)")

    # Pre-validate dimensions so zip() cannot silently truncate.
    dim = len(train_points[0])
    for vec in list(train_points) + list(query_list):
        if len(vec) != dim:
            raise ValueError("all vectors must have the same dimension")

    predictions = []
    for query in query_list:
        # (squared euclidean distance, training index) -> ties broken by index
        ranked = []
        for idx, point in enumerate(train_points):
            dist_sq = 0.0
            for a, b in zip(point, query):
                diff = float(a) - float(b)
                dist_sq += diff * diff
            ranked.append((dist_sq, idx))

        # Sort by distance, then by training input order for equal distances.
        ranked.sort(key=lambda item: (item[0], item[1]))

        neighbor_labels = [train_labels[i] for _, i in ranked[:k]]

        # Most common label; tie broken lexicographically (min wins).
        counts = Counter(neighbor_labels)
        best_count = max(counts.values())
        prediction = min(label for label, c in counts.items() if c == best_count)
        predictions.append(prediction)

    return predictions
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:105` · Started `2026-12-11T20:02:17.424501+00:00` · Exit code `0`

```python
import math


def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for queries using k-nearest-neighbor voting.

    For each query vector, the k closest training vectors are selected by
    Euclidean distance (ties broken by training input order). The prediction
    is the most common label among those neighbors, with vote ties broken
    lexicographically.
    """
    if not points or k <= 0:
        return []

    k = min(k, len(points))
    predictions = []

    for query in queries:
        # Compute Euclidean distances to all training points.
        distances = []
        for idx, point in enumerate(points):
            sq_sum = 0.0
            for a, b in zip(query, point):
                diff = a - b
                sq_sum += diff * diff
            distances.append((sq_sum, idx))

        # Sort by distance (tie broken by training input order = index).
        distances.sort()
        nearest = distances[:k]

        # Count votes among the k nearest neighbors.
        votes = {}
        for _, idx in nearest:
            label = labels[idx]
            votes[label] = votes.get(label, 0) + 1

        # Choose the most common label; break vote ties lexicographically.
        best_label = None
        best_count = -1
        for label in sorted(votes):
            count = votes[label]
            if count > best_count:
                best_count = count
                best_label = label

        predictions.append(best_label)

    return predictions
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:106` · Started `2026-12-11T20:02:22.829723+00:00` · Exit code `0`

```python
import math


def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for queries using k-nearest neighbors.

    Args:
        points:  Training vectors (list of sequences of numbers).
        labels:  Label for each training vector.
        queries: Query vectors to classify.
        k:       Number of nearest training vectors to consider.

    Returns:
        A list of predicted labels, in query order.

    Notes:
        - Neighbors are chosen by Euclidean distance; distance ties are
          broken by training input order (the sort is stable and the
          candidates are generated in index order).
        - The predicted label is the most common label among the k
          neighbors; vote ties are broken lexicographically (smallest
          label wins).
    """
    if not isinstance(k, int) or k < 1:
        raise ValueError("k must be a positive integer")
    if len(points) != len(labels):
        raise ValueError("points and labels must have the same length")
    if len(points) == 0:
        raise ValueError("training set must not be empty")

    n = len(points)
    k_eff = min(k, n)
    predictions = []

    for query in queries:
        # Squared Euclidean distance (monotonic w.r.t. actual distance, so
        # it yields the same neighbor ordering).  Candidates are produced
        # in training input order and sorted with a stable sort, therefore
        # equal distances keep the earlier training index first.
        ranked = sorted(
            ((_squared_distance(query, point), index)
             for index, point in enumerate(points)),
            key=lambda item: item[0],
        )

        # Tally votes among the k nearest neighbors.
        votes = {}
        for _, index in ranked[:k_eff]:
            label = labels[index]
            votes[label] = votes.get(label, 0) + 1

        # Most votes wins; ties are broken lexicographically (min label).
        best_count = max(votes.values())
        prediction = min(label for label, count in votes.items()
                         if count == best_count)
        predictions.append(prediction)

    return predictions


def _squared_distance(a, b):
    """Squared Euclidean distance between two vectors of equal length."""
    if len(a) != len(b):
        raise ValueError("query and training vectors must have equal length")
    total = 0
    for x, y in zip(a, b):
        diff = x - y
        total += diff * diff
    return total
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:107` · Started `2026-12-11T20:02:50.564768+00:00` · Exit code `0`

```python
def predict_nearest_neighbors(points, labels, queries, k):
    """Predict labels for queries using k-nearest neighbors with Euclidean distance.

    For each query, the k closest training vectors are selected by Euclidean
    distance (ties broken by training input order, i.e. lower index wins).
    The prediction is the most common label among those neighbors, with vote
    ties broken lexicographically (smallest label wins).

    Args:
        points: list of training vectors (each a sequence of numbers).
        labels: list of labels, one per training vector.
        queries: list of query vectors.
        k: number of neighbors to consider.

    Returns:
        List of predictions, one per query, in query order.
    """
    predictions = []
    for query in queries:
        # Compute squared Euclidean distances to all training points.
        # Using squared distance preserves ordering and avoids a sqrt dependency.
        dists = []
        for idx, point in enumerate(points):
            sq_dist = 0.0
            for a, b in zip(query, point):
                diff = a - b
                sq_dist += diff * diff
            dists.append((sq_dist, idx))

        # Sort by distance; Python's stable sort keeps original order for ties,
        # but sorting on (sq_dist, idx) makes the tie-break explicit.
        dists.sort(key=lambda t: (t[0], t[1]))

        # Take the k nearest neighbors.
        nearest = dists[:k]

        # Tally votes.
        counts = {}
        for _, idx in nearest:
            label = labels[idx]
            counts[label] = counts.get(label, 0) + 1

        # Most common label; ties broken lexicographically (smallest label).
        best_label = None
        best_count = -1
        for label in sorted(counts):
            if counts[label] > best_count:
                best_count = counts[label]
                best_label = label

        predictions.append(best_label)

    return predictions
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:108` · Started `2026-12-11T20:02:59.032750+00:00` · Exit code `0`

```python
"""k-nearest-neighbour classification with deterministic tie-breaking."""

import heapq
from collections import Counter


def _squared_euclidean(u, v):
    """Squared Euclidean distance (ordering-equivalent to Euclidean distance)."""
    total = 0.0
    for a, b in zip(u, v):
        d = a - b
        total += d * d
    return total


def predict_nearest_neighbors(points, labels, queries, k):
    """Predict the label of each query as the majority label among its k
    nearest training points.

    Distance ties are broken by training input order; vote ties are broken
    by the lexicographically smallest label. Predictions are returned in
    query order.
    """
    points = list(points)
    labels = list(labels)
    queries = list(queries)

    if len(points) != len(labels):
        raise ValueError("points and labels must have the same length")
    if not points:
        raise ValueError("at least one training point is required")
    if int(k) < 1:
        raise ValueError("k must be a positive integer")

    dim = len(points[0])
    k = min(int(k), len(points))

    predictions = []
    for query in queries:
        if len(query) != dim:
            raise ValueError("all vectors must have the same dimension")

        # heapq.nsmallest with key (distance, index) keeps the training input
        # order whenever distances are equal.
        neighbors = heapq.nsmallest(
            k,
            range(len(points)),
            key=lambda i: (_squared_euclidean(points[i], query), i),
        )

        counts = Counter(labels[i] for i in neighbors)

        # Largest vote count first; ties resolved lexicographically.
        best = min(counts.items(), key=lambda item: (-item[1], str(item[0])))[0]
        predictions.append(best)

    return predictions
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        [
          0,
          0
        ],
        [
          0,
          2
        ],
        [
          2,
          0
        ],
        [
          8,
          8
        ],
        [
          9,
          7
        ],
        [
          8,
          9
        ]
      ],
      [
        "A",
        "A",
        "A",
        "B",
        "B",
        "B"
      ],
      [
        [
          1,
          1
        ],
        [
          9,
          8
        ]
      ],
      3
    ]
  }
]
```

## fit_straight_line

### Task description

```text
Implement fit_straight_line(x, y) to fit the ordinary least-squares line with an intercept to two equal-length lists of numbers. Return a dictionary with numeric slope and intercept values. The x values are not all equal.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement fit_straight_line(x, y) to fit the ordinary least-squares line with an intercept to two equal-length lists of numbers. Return a dictionary with numeric slope and intercept values. The x values are not all equal.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement fit_straight_line(x, y) to fit the ordinary least-squares line with an intercept to two equal-length lists of numbers. Return a dictionary with numeric slope and intercept values. The x values are not all equal.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:109` · Started `2026-12-11T20:03:43.472736+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares straight line with intercept to (x, y) data.

    Parameters
    ----------
    x, y : lists of numbers, equal length
        The x values must not all be equal.

    Returns
    -------
    dict
        {'slope': float, 'intercept': float}
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n < 2:
        raise ValueError("need at least two points to fit a line")

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(x, y):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    if sxx == 0:
        raise ValueError("x values are all equal; slope is undefined")

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x
    return {"slope": float(slope), "intercept": float(intercept)}
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:110` · Started `2026-12-11T20:03:47.864099+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares line y = slope*x + intercept.

    Parameters
    ----------
    x, y : list of numbers
        Equal-length sequences; x must not be constant.

    Returns
    -------
    dict
        {'slope': float, 'intercept': float}
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n < 2:
        raise ValueError("at least two points are required")

    x = [float(v) for v in x]
    y = [float(v) for v in y]

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = sum((xi - mean_x) ** 2 for xi in x)
    if sxx == 0.0:
        raise ValueError("x values must not all be equal")
    sxy = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": slope, "intercept": intercept}
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:111` · Started `2026-12-11T20:03:57.395029+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares line y = slope * x + intercept.

    Args:
        x: List of numbers (not all equal).
        y: List of numbers, same length as x.

    Returns:
        A dict with numeric 'slope' and 'intercept' values.

    Raises:
        ValueError: If the input lists are empty or have different lengths.
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n == 0:
        raise ValueError("x and y must be non-empty")

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(x, y):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x
    return {"slope": slope, "intercept": intercept}
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:112` · Started `2026-12-11T20:04:03.063215+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares line with intercept to data (x, y).

    Args:
        x: list of numbers (independent variable).
        y: list of numbers (dependent variable), same length as x.

    Returns:
        A dict with keys "slope" and "intercept" (floats).

    Raises:
        ValueError: if the lists are of unequal length, empty,
                    or all x values are equal.
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n == 0:
        raise ValueError("x and y must not be empty")

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(x, y):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    if sxx == 0.0:
        raise ValueError("all x values are equal; slope is undefined")

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": float(slope), "intercept": float(intercept)}
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:113` · Started `2026-12-11T20:04:11.212216+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares line y = slope * x + intercept.

    Args:
        x: List of numbers (not all equal).
        y: List of numbers, same length as x.

    Returns:
        A dictionary with keys 'slope' and 'intercept'.
    """
    n = len(x)
    if n != len(y):
        raise ValueError("x and y must have the same length")
    if n < 2:
        raise ValueError("at least two points are required")

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(x, y):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": slope, "intercept": intercept}
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:114` · Started `2026-12-11T20:04:15.391886+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares line (with intercept) to data.

    Parameters
    ----------
    x, y : list of numbers
        Equal-length sequences of numeric values. The x values are not all
        equal, so the slope is well defined.

    Returns
    -------
    dict
        A dictionary with keys 'slope' and 'intercept' holding the numeric
        least-squares slope and intercept of the best-fit line
        y = slope * x + intercept.
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n < 2:
        raise ValueError("at least two data points are required")

    # Convert to floats to avoid integer-division surprises.
    xs = [float(v) for v in x]
    ys = [float(v) for v in y]

    mean_x = sum(xs) / n
    mean_y = sum(ys) / n

    # Centered sums of squares / cross-products.
    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(xs, ys):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    if sxx == 0.0:
        raise ValueError("x values are all equal; slope is undefined")

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": slope, "intercept": intercept}
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:115` · Started `2026-12-11T20:04:23.662655+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares straight line y = slope * x + intercept.

    Parameters
    ----------
    x, y : lists of numbers, equal length, with x values not all equal.

    Returns
    -------
    dict with numeric 'slope' and 'intercept' keys.
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n < 2:
        raise ValueError("at least two points are required")

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = sum((xi - mean_x) ** 2 for xi in x)
    sxy = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))

    if sxx == 0:
        raise ValueError("x values are all equal; slope is undefined")

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": slope, "intercept": intercept}
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:116` · Started `2026-12-11T20:04:28.762268+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit the ordinary least-squares line y = slope*x + intercept.

    x and y must be equal-length sequences of numbers, and the x values
    must not all be equal. Returns a dict with numeric 'slope' and
    'intercept' keys.
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")

    n = len(x)
    if n < 2:
        raise ValueError("at least two data points are required")

    x_vals = [float(v) for v in x]
    y_vals = [float(v) for v in y]

    x_mean = sum(x_vals) / n
    y_mean = sum(y_vals) / n

    sxx = sum((xi - x_mean) ** 2 for xi in x_vals)
    if sxx == 0.0:
        raise ValueError("x values are all equal; slope is undefined")

    sxy = sum((xi - x_mean) * (yi - y_mean)
              for xi, yi in zip(x_vals, y_vals))

    slope = sxy / sxx
    intercept = y_mean - slope * x_mean

    return {"slope": slope, "intercept": intercept}
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:117` · Started `2026-12-11T20:04:46.084044+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit the ordinary least-squares line y = slope * x + intercept.

    Parameters
    ----------
    x, y : lists of numbers
        Equal-length sequences of observations. Not all x values are equal.

    Returns
    -------
    dict
        {"slope": <float>, "intercept": <float>}
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    if len(x) == 0:
        raise ValueError("x and y must be non-empty")

    n = len(x)
    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(x, y):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    if sxx == 0:
        raise ValueError("x values are all equal; slope is undefined")

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x
    return {"slope": slope, "intercept": intercept}
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:118` · Started `2026-12-11T20:04:51.727452+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares straight line y = slope * x + intercept.

    Parameters
    ----------
    x, y : sequence of numbers
        Equal-length sequences of observations.  The x values are not all
        equal, so the least-squares solution is unique.

    Returns
    -------
    dict
        A dictionary with keys "slope" and "intercept" holding Python
        floats computed by ordinary least squares with an intercept.
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")

    n = len(x)
    if n == 0:
        raise ValueError("x and y must be non-empty")

    xs = [float(v) for v in x]
    ys = [float(v) for v in y]

    mean_x = sum(xs) / n
    mean_y = sum(ys) / n

    # Sum of squared deviations of x and sum of cross deviations.
    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(xs, ys):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    if sxx == 0.0:
        raise ValueError("x values are not all equal; slope is undefined")

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": slope, "intercept": intercept}
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:119` · Started `2026-12-11T20:05:07.656211+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares line y = slope * x + intercept.

    Parameters
    ----------
    x : list of float
        Independent variable values (not all equal).
    y : list of float
        Dependent variable values, same length as x.

    Returns
    -------
    dict
        Dictionary with keys "slope" and "intercept".
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n < 2:
        raise ValueError("at least two data points are required")

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = 0.0
    sxy = 0.0
    for xi, yi in zip(x, y):
        dx = xi - mean_x
        sxx += dx * dx
        sxy += dx * (yi - mean_y)

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": slope, "intercept": intercept}
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:120` · Started `2026-12-11T20:05:12.910300+00:00` · Exit code `0`

```python
def fit_straight_line(x, y):
    """Fit an ordinary least-squares line (with intercept) to the data.

    Parameters
    ----------
    x : list of numbers
        Independent variable values.
    y : list of numbers
        Dependent variable values. Must be the same length as x.

    Returns
    -------
    dict
        A dictionary with keys 'slope' and 'intercept' containing the
        numeric OLS estimates.

    Raises
    ------
    ValueError
        If x and y have different lengths, are empty, or if all x values
        are equal (slope would be undefined).
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    n = len(x)
    if n == 0:
        raise ValueError("x and y must not be empty")

    x = [float(v) for v in x]
    y = [float(v) for v in y]

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    sxx = sum((xi - mean_x) ** 2 for xi in x)
    if sxx == 0.0:
        raise ValueError("all x values are equal; slope is undefined")

    sxy = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))

    slope = sxy / sxx
    intercept = mean_y - slope * mean_x

    return {"slope": slope, "intercept": intercept}
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        1,
        2,
        3,
        4
      ],
      [
        2,
        3,
        5,
        6
      ]
    ]
  }
]
```

## cluster_kmeans

### Task description

```text
Implement cluster_kmeans(points, k) for a list of equal-length vectors. Initialize centers from the first k distinct points in input order. Alternate assigning points to the nearest center by Euclidean distance and replacing each nonempty center with its assigned points' mean. Break distance ties by center index. Stop when assignments stabilize or after 20 update steps. Return the final zero-based cluster assignments in input order.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | timeout | — | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | timeout | — | 0 |

### Exact prompts

#### Prompt 1

```text
Implement cluster_kmeans(points, k) for a list of equal-length vectors. Initialize centers from the first k distinct points in input order. Alternate assigning points to the nearest center by Euclidean distance and replacing each nonempty center with its assigned points' mean. Break distance ties by center index. Stop when assignments stabilize or after 20 update steps. Return the final zero-based cluster assignments in input order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement cluster_kmeans(points, k) for a list of equal-length vectors. Initialize centers from the first k distinct points in input order. Alternate assigning points to the nearest center by Euclidean distance and replacing each nonempty center with its assigned points' mean. Break distance ties by center index. Stop when assignments stabilize or after 20 update steps. Return the final zero-based cluster assignments in input order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:121` · Started `2026-12-11T20:05:21.443426+00:00` · Exit code `0`

```python
def cluster_kmeans(points, k):
    """Cluster equal-length vectors with k-means.

    Centers are initialized from the first k distinct points in input
    order. Each iteration assigns every point to the nearest center by
    Euclidean distance (ties broken by lowest center index), then
    replaces each nonempty center with the mean of its assigned points.
    Stops when assignments stabilize or after 20 update steps.

    Returns a list of zero-based cluster assignments in input order.
    """
    n = len(points)
    if n == 0 or k <= 0:
        return []

    # Initialize centers from the first k distinct points in input order.
    centers = []
    seen = set()
    for p in points:
        t = tuple(p)
        if t not in seen:
            seen.add(t)
            centers.append(list(p))
            if len(centers) == k:
                break

    num_centers = len(centers)
    assignments = [-1] * n

    for _ in range(20):
        # Assignment step: nearest center by Euclidean distance,
        # ties broken by center index.
        new_assignments = []
        for p in points:
            best_idx = 0
            best_dist = None
            for i in range(num_centers):
                c = centers[i]
                d = sum((a - b) * (a - b) for a, b in zip(p, c))
                if best_dist is None or d < best_dist:
                    best_dist = d
                    best_idx = i
            new_assignments.append(best_idx)

        # Stop when assignments stabilize.
        if new_assignments == assignments:
            break
        assignments = new_assignments

        # Update step: replace each nonempty center with the mean of
        # its assigned points.
        sums = [None] * num_centers
        counts = [0] * num_centers
        for p, a in zip(points, assignments):
            counts[a] += 1
            if sums[a] is None:
                sums[a] = [float(v) for v in p]
            else:
                for j, v in enumerate(p):
                    sums[a][j] += v
        for i in range(num_centers):
            if counts[i] > 0:
                centers[i] = [s / counts[i] for s in sums[i]]

    return assignments
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:122` · Started `2026-12-11T20:05:34.585125+00:00` · Exit code `0`

```python
import math


def _euclidean(a, b):
    """Euclidean distance between two equal-length vectors."""
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def cluster_kmeans(points, k):
    """Cluster equal-length vectors with a deterministic k-means variant.

    Centers are initialized from the first k distinct points in input order.
    Assignments (nearest center, ties broken by lowest center index) and
    center updates (mean of assigned points; empty centers are left untouched)
    alternate until assignments stabilize or 20 update steps are performed.

    Returns the final zero-based cluster assignments in input order.
    """
    if not isinstance(k, int) or k <= 0:
        raise ValueError("k must be a positive integer")
    if not points:
        return []

    dim = len(points[0])
    for p in points:
        if len(p) != dim:
            raise ValueError("all vectors must have equal length")

    # --- initialization: first k distinct points, in input order ---
    centers = []
    seen = set()
    for p in points:
        key = tuple(p)
        if key in seen:
            continue
        seen.add(key)
        centers.append([float(x) for x in p])
        if len(centers) == k:
            break
    if len(centers) < k:
        raise ValueError("not enough distinct points to initialize %d centers" % k)

    assignments = None
    updates = 0
    while updates < 20:
        # --- assignment step: nearest center, ties -> lowest center index ---
        current = []
        for p in points:
            best = 0
            best_d = _euclidean(p, centers[0])
            for i in range(1, k):
                d = _euclidean(p, centers[i])
                if d < best_d:  # strict: ties keep the smaller index
                    best_d = d
                    best = i
            current.append(best)

        # --- convergence check ---
        if assignments is not None and current == assignments:
            break
        assignments = current

        # --- update step: mean of each nonempty cluster ---
        sums = [[0.0] * dim for _ in range(k)]
        counts = [0] * k
        for p, ci in zip(points, assignments):
            counts[ci] += 1
            for j in range(dim):
                sums[ci][j] += float(p[j])
        for ci in range(k):
            if counts[ci] > 0:
                n = counts[ci]
                centers[ci] = [s / n for s in sums[ci]]

        updates += 1

    return assignments
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:123` · Started `2026-12-11T20:06:02.551112+00:00` · Exit code `0`

```python
def cluster_kmeans(points, k):
    """Cluster points using k-means with deterministic initialization.

    Centers are initialized from the first k distinct points in input order.
    Alternates between assigning each point to the nearest center (Euclidean
    distance, ties broken by lower center index) and updating each nonempty
    center to the mean of its assigned points. Stops when assignments stabilize
    or after 20 update steps.

    Returns the final zero-based cluster assignments in input order.
    """
    if not points:
        return []

    n = len(points)
    dim = len(points[0])

    # Initialize centers from the first k distinct points in input order.
    centers = []
    seen = []
    for p in points:
        is_distinct = True
        for s in seen:
            if list(p) == list(s):
                is_distinct = False
                break
        if is_distinct:
            centers.append(list(p))
            seen.append(p)
            if len(centers) == k:
                break

    # If fewer than k distinct points exist, fill remaining centers by repeating
    # the last distinct point so that indices remain valid.
    while len(centers) < k:
        centers.append(list(centers[-1]) if centers else [0.0] * dim)

    num_centers = len(centers)

    def dist2(a, b):
        total = 0.0
        for x, y in zip(a, b):
            d = x - y
            total += d * d
        return total

    assignments = [-1] * n

    for _ in range(20):
        # Assignment step: nearest center, ties broken by center index.
        new_assignments = []
        for p in points:
            best_idx = 0
            best_d = dist2(p, centers[0])
            for ci in range(1, num_centers):
                d = dist2(p, centers[ci])
                if d < best_d:
                    best_d = d
                    best_idx = ci
            new_assignments.append(best_idx)

        # Update step: replace each nonempty center with the mean of its points.
        sums = [[0.0] * dim for _ in range(num_centers)]
        counts = [0] * num_centers
        for p, ci in zip(points, new_assignments):
            counts[ci] += 1
            s = sums[ci]
            for j in range(dim):
                s[j] += p[j]

        for ci in range(num_centers):
            if counts[ci] > 0:
                centers[ci] = [sums[ci][j] / counts[ci] for j in range(dim)]

        if new_assignments == assignments:
            assignments = new_assignments
            break
        assignments = new_assignments

    return assignments
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:124` · Started `2026-12-11T20:06:10.857772+00:00` · Exit code `0`

```python
def _squared_distance(a, b):
    total = 0.0
    for x, y in zip(a, b):
        diff = x - y
        total += diff * diff
    return total


def _assign(points, centers):
    '''Return the nearest center index for each point.
    Distance ties are broken by the lowest center index.'''
    assignments = []
    for point in points:
        best_index = 0
        best_dist = _squared_distance(point, centers[0])
        for index in range(1, len(centers)):
            dist = _squared_distance(point, centers[index])
            if dist < best_dist:
                best_dist = dist
                best_index = index
        assignments.append(best_index)
    return assignments


def _update(points, assignments, centers, k):
    '''Replace each nonempty center with the mean of its assigned points.
    Centers of empty clusters are left unchanged.'''
    groups = [[] for _ in range(k)]
    for point, cluster in zip(points, assignments):
        groups[cluster].append(point)
    new_centers = []
    for cluster in range(k):
        group = groups[cluster]
        if group:
            new_centers.append(
                [sum(values) / len(group) for values in zip(*group)]
            )
        else:
            new_centers.append(list(centers[cluster]))
    return new_centers


def cluster_kmeans(points, k):
    '''Cluster a list of equal-length vectors into k clusters.

    Centers are initialized from the first k distinct points in input
    order. Assignments (nearest center by Euclidean distance, ties broken
    by lowest center index) and center updates (mean of assigned points)
    alternate until the assignments stabilize or 20 update steps have run.

    Returns the final zero-based cluster assignments in input order.
    '''
    try:
        k = int(k)
    except (TypeError, ValueError):
        raise ValueError('k must be a positive integer')
    if k < 1:
        raise ValueError('k must be a positive integer')

    points = [list(point) for point in points]
    if not points:
        return []

    distinct = []
    seen = set()
    for point in points:
        key = tuple(point)
        if key not in seen:
            seen.add(key)
            distinct.append(point)
    if len(distinct) < k:
        raise ValueError('need at least k distinct points to initialize centers')

    centers = [list(point) for point in distinct[:k]]
    assignments = _assign(points, centers)
    previous = None
    updates = 0
    while updates < 20 and assignments != previous:
        previous = assignments
        centers = _update(points, assignments, centers, k)
        assignments = _assign(points, centers)
        updates += 1
    return assignments
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:125` · Started `2026-12-11T20:07:35.673693+00:00` · Exit code `0`

```python
def cluster_kmeans(points, k):
    '''
    Cluster points into k groups using Lloyd's k-means algorithm.

    Centers are initialized from the first k distinct points in input
    order. Each iteration assigns every point to the nearest center by
    Euclidean distance (ties broken by the lowest center index) and then
    replaces each nonempty center with the mean of its assigned points.
    Stops as soon as the assignments stabilize, or after 20 update steps.

    Returns the zero-based cluster index for each point, in input order.
    '''
    if k <= 0:
        raise ValueError('k must be a positive integer')
    if not points:
        raise ValueError('points must contain at least one vector')

    dim = len(points[0])
    for p in points:
        if len(p) != dim:
            raise ValueError('all points must have the same length')

    # Initialize centers from the first k distinct points, in input order.
    centers = []
    seen = set()
    for p in points:
        key = tuple(p)
        if key not in seen:
            seen.add(key)
            centers.append(list(p))
            if len(centers) == k:
                break
    if len(centers) < k:
        raise ValueError('need at least k distinct points to form k clusters')

    n = len(points)
    assignments = [-1] * n  # sentinel: not yet assigned

    for _ in range(20):
        # Assignment step: nearest center by Euclidean distance.
        # Comparing squared distances preserves the ordering, so no
        # square root is needed. Ties keep the lowest center index
        # because we only replace on a strictly smaller distance.
        new_assignments = []
        for p in points:
            best_index = 0
            best_dist = None
            for index, center in enumerate(centers):
                dist = 0.0
                for a, b in zip(p, center):
                    diff = a - b
                    dist += diff * diff
                if best_dist is None or dist < best_dist:
                    best_dist = dist
                    best_index = index
            new_assignments.append(best_index)

        # Stop when the assignments have stabilized.
        if new_assignments == assignments:
            break
        assignments = new_assignments

        # Update step: move each nonempty center to its cluster mean.
        for index in range(k):
            members = [points[i] for i in range(n) if assignments[i] == index]
            if members:
                count = len(members)
                centers[index] = [
                    sum(member[j] for member in members) / count
                    for j in range(dim)
                ]

    return assignments
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:126` · Started `2026-12-11T20:08:29.920157+00:00` · Exit code `0`

```python
'''
Cluster points into k groups using Lloyd's k-means.

Centers start as the first k distinct points in input order. Distance ties
are broken by the lowest center index. Assignment and center updates
alternate, stopping when assignments stop changing or after 20 update steps.
'''


def cluster_kmeans(points, k):
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k must be a positive integer")
    if not points:
        raise ValueError("points must be non-empty")

    dim = len(points[0])
    if any(len(p) != dim for p in points):
        raise ValueError("all vectors must have equal length")

    # Centers: the first k distinct points, in input order.
    centers = []
    seen = set()
    for p in points:
        key = tuple(p)
        if key in seen:
            continue
        seen.add(key)
        centers.append([float(v) for v in p])
        if len(centers) == k:
            break
    if len(centers) < k:
        raise ValueError("not enough distinct points for k=%d" % k)

    def assign(centers):
        out = []
        for p in points:
            best_idx = 0
            best_d = None
            for i, c in enumerate(centers):
                d = 0.0
                for a, b in zip(p, c):
                    diff = float(a) - b
                    d += diff * diff  # squared Euclidean: same ordering/ties
                if best_d is None or d < best_d:  # ties keep lower index
                    best_d = d
                    best_idx = i
            out.append(best_idx)
        return out

    def update(assignments):
        counts = [0] * k
        sums = [[0.0] * dim for _ in range(k)]
        for p, a in zip(points, assignments):
            counts[a] += 1
            row = sums[a]
            for j, v in enumerate(p):
                row[j] += float(v)
        new_centers = []
        for i in range(k):
            if counts[i]:
                new_centers.append([s / counts[i] for s in sums[i]])
            else:
                new_centers.append(list(centers[i]))  # nonempty clusters only
        return new_centers

    assignments = assign(centers)
    for _ in range(20):  # at most 20 update steps
        centers = update(assignments)
        new_assignments = assign(centers)
        if new_assignments == assignments:
            break
        assignments = new_assignments
    return assignments
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:127` · Started `2026-12-11T20:09:30.979162+00:00` · Exit code `0`

```python
def cluster_kmeans(points, k):
    if k <= 0:
        return [0] * len(points) if points else []

    # Initialize centers from the first k distinct points in input order.
    centers = []
    seen = set()
    for p in points:
        key = tuple(p)
        if key not in seen:
            seen.add(key)
            centers.append(list(p))
            if len(centers) == k:
                break

    # If fewer distinct points than k, pad with duplicates of existing centers
    # so we always have k centers (points are still assigned to nearest).
    while len(centers) < k and centers:
        centers.append(list(centers[len(centers) % max(len(centers), 1)]))

    n = len(points)
    if n == 0 or not centers:
        return []

    def dist2(a, b):
        s = 0.0
        for x, y in zip(a, b):
            d = x - y
            s += d * d
        return s

    assignments = [0] * n
    prev = None

    for _ in range(20):
        # Assignment step: nearest center, ties broken by center index.
        new_assignments = []
        for p in points:
            best_idx = 0
            best_d = dist2(p, centers[0])
            for ci in range(1, len(centers)):
                d = dist2(p, centers[ci])
                if d < best_d:
                    best_d = d
                    best_idx = ci
            new_assignments.append(best_idx)

        if new_assignments == prev:
            assignments = new_assignments
            break
        assignments = new_assignments
        prev = new_assignments

        # Update step: replace each nonempty center with mean of its points.
        sums = [[0.0] * len(centers[0]) for _ in centers]
        counts = [0] * len(centers)
        for p, a in zip(points, assignments):
            counts[a] += 1
            for j, v in enumerate(p):
                sums[a][j] += v
        for ci in range(len(centers)):
            if counts[ci] > 0:
                centers[ci] = [s / counts[ci] for s in sums[ci]]

    return assignments
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:128` · Started `2026-12-11T20:09:37.740119+00:00` · Exit code `—`

No model reply was recorded.

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:129` · Started `2026-12-11T20:11:37.755712+00:00` · Exit code `0`

```python
def cluster_kmeans(points, k):
    """Cluster equal-length vectors using Lloyd's algorithm.

    Centers are initialized from the first k distinct points in input order.
    Points are assigned to the nearest center by Euclidean distance (ties go
    to the lower center index). Each nonempty center is replaced by the mean
    of its assigned points. Iteration stops when assignments stabilize or
    after 20 update steps. Returns the final zero-based cluster assignments
    in input order.
    """
    n = len(points)
    if n == 0:
        return []
    if k <= 0:
        raise ValueError("k must be a positive integer")

    # Initialize centers from the first k distinct points in input order.
    centers = []
    seen = []
    for p in points:
        if p not in seen:
            seen.append(p)
            centers.append(list(p))
            if len(centers) == k:
                break

    dim = len(points[0])

    def nearest_center(point):
        best_idx = 0
        best_dist = None
        for idx, c in enumerate(centers):
            dist = 0.0
            for d in range(dim):
                diff = point[d] - c[d]
                dist += diff * diff
            if best_dist is None or dist < best_dist:
                best_dist = dist
                best_idx = idx
        return best_idx

    assignments = [0] * n
    max_steps = 20
    for _ in range(max_steps):
        # Assignment step.
        new_assignments = [nearest_center(p) for p in points]

        if new_assignments == assignments:
            break
        assignments = new_assignments

        # Update step: replace each nonempty center with its cluster mean.
        sums = [[0.0] * dim for _ in range(len(centers))]
        counts = [0] * len(centers)
        for point, a in zip(points, assignments):
            counts[a] += 1
            for d in range(dim):
                sums[a][d] += point[d]
        for idx in range(len(centers)):
            if counts[idx] > 0:
                centers[idx] = [s / counts[idx] for s in sums[idx]]

    return assignments
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:130` · Started `2026-12-11T20:11:44.695721+00:00` · Exit code `0`

```python
def cluster_kmeans(points, k):
    """K-means clustering with deterministic initialization and tie-breaking.

    points : list of equal-length vectors (sequences of numbers)
    k      : number of clusters (positive int)

    Centers are initialized with the first k *distinct* points taken in input
    order.  Assignments (nearest center by Euclidean distance, ties broken by
    the lowest center index) and center updates (each nonempty center becomes
    the mean of its assigned points; an empty center keeps its previous value)
    alternate until the assignments stop changing or 20 update steps have been
    performed.

    Returns the final zero-based cluster assignments, in input order.
    """
    if k <= 0:
        raise ValueError("k must be a positive integer")
    if not points:
        return []

    # --- validate / normalize input -------------------------------------
    data = [[float(x) for x in p] for p in points]
    dim = len(data[0])
    if any(len(p) != dim for p in data):
        raise ValueError("all points must have the same length")

    # --- initialization: first k distinct points, input order ------------
    seen = set()
    centers = []
    for p in data:
        key = tuple(p)
        if key in seen:
            continue
        seen.add(key)
        centers.append(list(p))
        if len(centers) == k:
            break
    if len(centers) < k:
        raise ValueError("need at least k distinct points")

    # --- helpers ----------------------------------------------------------
    def dist2(a, b):
        return sum((x - y) ** 2 for x, y in zip(a, b))

    def assign(cs):
        labels = []
        for p in data:
            best, best_d = 0, dist2(p, cs[0])
            for j in range(1, len(cs)):  # strict '<' => ties -> smaller index
                d = dist2(p, cs[j])
                if d < best_d:
                    best, best_d = j, d
            labels.append(best)
        return labels

    def update(cs, labels):
        d = len(cs[0])
        sums = [[0.0] * d for _ in cs]
        counts = [0] * len(cs)
        for p, c in zip(data, labels):
            counts[c] += 1
            acc = sums[c]
            for i, v in enumerate(p):
                acc[i] += v
        out = []
        for j, c in enumerate(cs):
            if counts[j] == 0:  # empty center: keep its previous value
                out.append(list(c))
            else:
                out.append([s / counts[j] for s in sums[j]])
        return out

    # --- main loop: alternate assignment and update -----------------------
    labels = assign(centers)
    for _ in range(20):
        centers = update(centers, labels)
        new_labels = assign(centers)
        stable = (new_labels == labels)
        labels = new_labels
        if stable:
            break
    return labels
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:131` · Started `2026-12-11T20:12:27.292468+00:00` · Exit code `0`

```python
def cluster_kmeans(points, k):
    """Simple k-means clustering.

    Centers are initialized from the first k distinct points in input order.
    Points are assigned to the nearest center by Euclidean distance (ties
    broken by center index). Each nonempty center is replaced by the mean of
    its assigned points; empty centers keep their previous value. Iteration
    stops when assignments stabilize or after 20 update steps.

    Returns the final zero-based cluster assignments in input order.
    """
    n = len(points)
    if n == 0 or k <= 0:
        return []

    # Initialize centers from the first k distinct points in input order.
    centers = []
    for p in points:
        if len(centers) == k:
            break
        is_distinct = True
        for c in centers:
            if len(c) == len(p) and all(a == b for a, b in zip(c, p)):
                is_distinct = False
                break
        if is_distinct:
            centers.append(list(p))

    k = len(centers)
    if k == 0:
        return [0] * n

    dim = len(centers[0])
    assignments = [0] * n

    for _ in range(20):
        # Assignment step: nearest center by Euclidean distance, ties by index.
        new_assignments = []
        for p in points:
            best_idx = 0
            best_dist = None
            for idx, c in enumerate(centers):
                dist = 0.0
                for d in range(dim):
                    diff = p[d] - c[d]
                    dist += diff * diff
                if best_dist is None or dist < best_dist:
                    best_dist = dist
                    best_idx = idx
            new_assignments.append(best_idx)

        stabilized = new_assignments == assignments
        assignments = new_assignments
        if stabilized:
            break

        # Update step: replace each nonempty center with the mean of its points.
        sums = [[0.0] * dim for _ in range(k)]
        counts = [0] * k
        for p, a in zip(points, assignments):
            counts[a] += 1
            row = sums[a]
            for d in range(dim):
                row[d] += p[d]
        for i in range(k):
            if counts[i] > 0:
                centers[i] = [sums[i][d] / counts[i] for d in range(dim)]
            # Empty centers keep their previous position.

    return assignments
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:132` · Started `2026-12-11T20:12:36.566073+00:00` · Exit code `—`

No model reply was recorded.

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        [
          0,
          0
        ],
        [
          8,
          8
        ],
        [
          0,
          1
        ],
        [
          9,
          8
        ],
        [
          1,
          0
        ],
        [
          8,
          9
        ]
      ],
      2
    ]
  }
]
```

## binary_classifier_metrics

### Task description

```text
Implement binary_classifier_metrics(actual, predicted) for nonempty, equal-length lists of 0/1 labels, with 1 as the positive class. Return a dictionary containing accuracy, precision, recall, and f1 as numbers between 0 and 1. Use 0 for any metric with a zero denominator.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement binary_classifier_metrics(actual, predicted) for nonempty, equal-length lists of 0/1 labels, with 1 as the positive class. Return a dictionary containing accuracy, precision, recall, and f1 as numbers between 0 and 1. Use 0 for any metric with a zero denominator.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement binary_classifier_metrics(actual, predicted) for nonempty, equal-length lists of 0/1 labels, with 1 as the positive class. Return a dictionary containing accuracy, precision, recall, and f1 as numbers between 0 and 1. Use 0 for any metric with a zero denominator.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:133` · Started `2026-12-11T20:14:36.576726+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and f1 for binary 0/1 labels.

    The positive class is 1. Any metric whose denominator would be zero
    is reported as 0.
    """
    tp = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 1)
    tn = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 0)
    fp = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 1)
    fn = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 0)

    total = len(actual)
    accuracy = (tp + tn) / total if total else 0

    precision = tp / (tp + fp) if (tp + fp) else 0
    recall = tp / (tp + fn) if (tp + fn) else 0
    if precision + recall:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:134` · Started `2026-12-11T20:14:40.752518+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall and F1 for binary 0/1 labels.

    Parameters
    ----------
    actual : list of int
        Ground-truth labels (0 or 1). Must be nonempty.
    predicted : list of int
        Predicted labels (0 or 1). Must be the same length as `actual`.

    Returns
    -------
    dict
        Dictionary with keys 'accuracy', 'precision', 'recall', 'f1', each
        a float in [0, 1]. Any metric whose denominator is zero evaluates to 0.
    """
    if not isinstance(actual, (list, tuple)) or not isinstance(predicted, (list, tuple)):
        raise TypeError("actual and predicted must be lists (or tuples) of 0/1 labels")
    if len(actual) == 0:
        raise ValueError("actual must be nonempty")
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have equal length")
    if len(predicted) == 0:
        raise ValueError("predicted must be nonempty")

    for a, p in zip(actual, predicted):
        if a not in (0, 1) or p not in (0, 1):
            raise ValueError("all labels must be 0 or 1")

    n = len(actual)

    tp = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 1)
    tn = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 0)
    fp = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 1)
    fn = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 0)

    accuracy = (tp + tn) / n if n else 0.0

    precision_den = tp + fp
    precision = tp / precision_den if precision_den else 0.0

    recall_den = tp + fn
    recall = tp / recall_den if recall_den else 0.0

    f1_den = precision + recall
    f1 = 2 * precision * recall / f1_den if f1_den else 0.0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:135` · Started `2026-12-11T20:14:49.884233+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and f1 for binary classification.

    Args:
        actual: Nonempty list of 0/1 labels (ground truth).
        predicted: Nonempty list of 0/1 labels (model output), same length as actual.

    Returns:
        Dict with keys 'accuracy', 'precision', 'recall', 'f1', each a number
        between 0 and 1. Any metric with a zero denominator is reported as 0.
    """
    total = len(actual)

    tp = 0
    fp = 0
    fn = 0
    tn = 0
    for a, p in zip(actual, predicted):
        if a == 1 and p == 1:
            tp += 1
        elif a == 0 and p == 1:
            fp += 1
        elif a == 1 and p == 0:
            fn += 1
        else:
            tn += 1

    accuracy = (tp + tn) / total if total else 0

    precision_den = tp + fp
    precision = tp / precision_den if precision_den else 0

    recall_den = tp + fn
    recall = tp / recall_den if recall_den else 0

    f1_den = precision + recall
    f1 = (2 * precision * recall) / f1_den if f1_den else 0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:136` · Started `2026-12-11T20:14:54.565575+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and F1 for binary labels.

    Args:
        actual: Nonempty list of 0/1 true labels (1 = positive class).
        predicted: Nonempty list of 0/1 predicted labels, same length as actual.

    Returns:
        Dict with keys 'accuracy', 'precision', 'recall', 'f1', each a
        float between 0 and 1. Metrics with a zero denominator are 0.
    """
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have the same length")
    if len(actual) == 0:
        raise ValueError("actual and predicted must be nonempty")

    tp = fp = tn = fn = 0
    for y, p in zip(actual, predicted):
        if p == 1 and y == 1:
            tp += 1
        elif p == 1 and y == 0:
            fp += 1
        elif p == 0 and y == 0:
            tn += 1
        else:
            fn += 1

    total = tp + fp + tn + fn
    accuracy = (tp + tn) / total if total else 0.0

    precision_denom = tp + fp
    precision = tp / precision_denom if precision_denom else 0.0

    recall_denom = tp + fn
    recall = tp / recall_denom if recall_denom else 0.0

    f1_denom = precision + recall
    f1 = 2 * precision * recall / f1_denom if f1_denom else 0.0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:137` · Started `2026-12-11T20:15:01.864845+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and f1 for binary (0/1) classification.

    Args:
        actual: nonempty list of 0/1 labels (ground truth).
        predicted: nonempty list of 0/1 labels (predictions), same length as actual.

    Returns:
        dict with keys 'accuracy', 'precision', 'recall', 'f1', each a number
        between 0 and 1. Any metric whose denominator is zero is reported as 0.
    """
    tp = 0
    tn = 0
    fp = 0
    fn = 0
    for a, p in zip(actual, predicted):
        if a == 1 and p == 1:
            tp += 1
        elif a == 0 and p == 0:
            tn += 1
        elif a == 0 and p == 1:
            fp += 1
        elif a == 1 and p == 0:
            fn += 1

    total = len(actual)
    accuracy = (tp + tn) / total if total > 0 else 0.0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall / (precision + recall)
          if (precision + recall) > 0 else 0.0)

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:138` · Started `2026-12-11T20:15:06.432184+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and F1 for binary classification.

    Args:
        actual: Nonempty list of 0/1 true labels (1 is the positive class).
        predicted: Nonempty list of 0/1 predicted labels, same length as actual.

    Returns:
        Dictionary with keys 'accuracy', 'precision', 'recall', 'f1', each a
        number between 0 and 1. Metrics with a zero denominator return 0.
    """
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have equal length")
    if len(actual) == 0:
        raise ValueError("actual and predicted must be nonempty")
    if any(x not in (0, 1) for x in actual) or any(x not in (0, 1) for x in predicted):
        raise ValueError("labels must be 0 or 1")

    tp = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 1)
    fp = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 1)
    fn = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 0)
    tn = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 0)
    n = len(actual)

    accuracy = (tp + tn) / n
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    if precision + recall > 0:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0.0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:139` · Started `2026-12-11T20:15:15.655410+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and f1 for binary classification.

    Labels are 0/1 with 1 as the positive class. Any metric whose
    denominator is zero is reported as 0.
    """
    tp = 0
    fp = 0
    fn = 0
    tn = 0
    for a, p in zip(actual, predicted):
        if p == 1 and a == 1:
            tp += 1
        elif p == 1 and a == 0:
            fp += 1
        elif p == 0 and a == 1:
            fn += 1
        else:
            tn += 1

    total = len(actual)
    accuracy = (tp + tn) / total if total else 0

    precision = tp / (tp + fp) if (tp + fp) else 0
    recall = tp / (tp + fn) if (tp + fn) else 0

    if precision + recall:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:140` · Started `2026-12-11T20:15:19.570387+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and F1 for binary 0/1 labels.

    Parameters
    ----------
    actual : list of int
        Ground-truth labels (1 is the positive class).
    predicted : list of int
        Predicted labels (1 is the positive class).

    Returns
    -------
    dict
        Dictionary with keys 'accuracy', 'precision', 'recall', and 'f1',
        each a float between 0 and 1. A metric with a zero denominator is 0.
    """
    if not isinstance(actual, list) or not isinstance(predicted, list):
        raise TypeError("actual and predicted must be lists")
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have equal length")
    if len(actual) == 0:
        raise ValueError("actual and predicted must be nonempty")
    for a, p in zip(actual, predicted):
        if a not in (0, 1) or p not in (0, 1):
            raise ValueError("labels must be 0 or 1")

    tp = fp = tn = fn = 0
    for a, p in zip(actual, predicted):
        if a == 1 and p == 1:
            tp += 1
        elif a == 0 and p == 1:
            fp += 1
        elif a == 0 and p == 0:
            tn += 1
        else:
            fn += 1

    n = len(actual)
    accuracy = (tp + tn) / n if n else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    if precision + recall:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0.0

    return {
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
    }
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:141` · Started `2026-12-11T20:15:29.705069+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and f1 for binary classification.

    Args:
        actual: List of 0/1 labels (ground truth).
        predicted: List of 0/1 labels (predictions), same length as actual.

    Returns:
        A dict with keys 'accuracy', 'precision', 'recall', 'f1'.
        Each value is a number between 0 and 1; 0.0 is returned for any
        metric whose denominator would be zero.
    """
    tp = 0
    tn = 0
    fp = 0
    fn = 0
    for a, p in zip(actual, predicted):
        if a == 1 and p == 1:
            tp += 1
        elif a == 0 and p == 0:
            tn += 1
        elif a == 0 and p == 1:
            fp += 1
        elif a == 1 and p == 0:
            fn += 1

    total = tp + tn + fp + fn
    accuracy = (tp + tn) / total if total > 0 else 0.0

    tp_fp = tp + fp
    precision = tp / tp_fp if tp_fp > 0 else 0.0

    tp_fn = tp + fn
    recall = tp / tp_fn if tp_fn > 0 else 0.0

    if precision + recall > 0:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0.0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:142` · Started `2026-12-11T20:15:35.369873+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and F1 for binary 0/1 labels.

    Parameters
    ----------
    actual : list of int
        Ground truth labels (1 = positive class).
    predicted : list of int
        Predicted labels (1 = positive class).

    Returns
    -------
    dict
        Dictionary with keys 'accuracy', 'precision', 'recall', and 'f1',
        each a float in [0, 1]. A metric whose denominator is zero is 0.
    """
    if not isinstance(actual, (list, tuple)) or not isinstance(predicted, (list, tuple)):
        raise TypeError("actual and predicted must be lists (or tuples) of 0/1 labels")
    if len(actual) == 0:
        raise ValueError("actual and predicted must be nonempty")
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have equal length")
    if any(label not in (0, 1) for label in actual):
        raise ValueError("actual must contain only 0/1 labels")
    if any(label not in (0, 1) for label in predicted):
        raise ValueError("predicted must contain only 0/1 labels")

    tp = fp = fn = tn = 0
    for y, y_hat in zip(actual, predicted):
        if y == 1 and y_hat == 1:
            tp += 1
        elif y == 0 and y_hat == 1:
            fp += 1
        elif y == 1 and y_hat == 0:
            fn += 1
        else:
            tn += 1

    total = tp + fp + fn + tn
    accuracy = (tp + tn) / total if total else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1_denom = precision + recall
    f1 = 2.0 * precision * recall / f1_denom if f1_denom else 0.0

    return {
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
    }
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:143` · Started `2026-12-11T20:15:47.913573+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and f1 for binary 0/1 labels.

    Both arguments must be nonempty, equal-length lists of 0/1 labels,
    with 1 as the positive class. Any metric whose denominator is zero
    is reported as 0.
    """
    n = len(actual)
    tp = 0
    fp = 0
    fn = 0
    tn = 0
    for a, p in zip(actual, predicted):
        if a == 1 and p == 1:
            tp += 1
        elif a == 0 and p == 1:
            fp += 1
        elif a == 1 and p == 0:
            fn += 1
        else:
            tn += 1

    accuracy = (tp + tn) / n
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    if precision + recall > 0:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:144` · Started `2026-12-11T20:15:53.015113+00:00` · Exit code `0`

```python
def binary_classifier_metrics(actual, predicted):
    """Compute accuracy, precision, recall, and F1 for binary 0/1 labels.

    Args:
        actual: Nonempty list of ground-truth labels (0 or 1).
        predicted: Nonempty list of predicted labels (0 or 1), same length
            as ``actual``. Class 1 is the positive class.

    Returns:
        Dict with keys 'accuracy', 'precision', 'recall', 'f1', each a
        float between 0 and 1. Metrics with a zero denominator are 0.
    """
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have the same length")
    if len(actual) == 0:
        raise ValueError("actual and predicted must be nonempty")

    tp = fp = tn = fn = 0
    for y, p in zip(actual, predicted):
        if p == 1 and y == 1:
            tp += 1
        elif p == 1 and y == 0:
            fp += 1
        elif p == 0 and y == 0:
            tn += 1
        else:  # p == 0 and y == 1
            fn += 1

    total = tp + fp + tn + fn
    accuracy = (tp + tn) / total if total else 0.0

    precision_denom = tp + fp
    precision = tp / precision_denom if precision_denom else 0.0

    recall_denom = tp + fn
    recall = tp / recall_denom if recall_denom else 0.0

    f1_denom = precision + recall
    f1 = 2 * precision * recall / f1_denom if f1_denom else 0.0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      [
        1,
        0,
        0,
        1,
        1,
        0
      ]
    ]
  }
]
```

## ai-01

### Task description

```text
Implement rank_passages(query, documents, k). Rank a list of documents by BM25 relevance to a query and return the zero-based indices of the top k. Tokenize by lowercasing and splitting on whitespace. Break ties by original input order.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement rank_passages(query, documents, k). Rank a list of documents by BM25 relevance to a query and return the zero-based indices of the top k. Tokenize by lowercasing and splitting on whitespace. Break ties by original input order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement rank_passages(query, documents, k). Rank a list of documents by BM25 relevance to a query and return the zero-based indices of the top k. Tokenize by lowercasing and splitting on whitespace. Break ties by original input order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:145` · Started `2026-12-11T20:16:01.921427+00:00` · Exit code `0`

```python
import math


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query.

    Tokenization: lowercase and split on whitespace.
    Returns the zero-based indices of the top k documents,
    breaking ties by original input order.
    """
    if k <= 0 or not documents:
        return []

    def tokenize(text):
        return str(text).lower().split()

    query_tokens = tokenize(query)
    doc_tokens = [tokenize(doc) for doc in documents]

    doc_lengths = [len(tokens) for tokens in doc_tokens]
    N = len(documents)
    avgdl = (sum(doc_lengths) / N) if N > 0 else 0.0

    # Term frequencies per document
    doc_tfs = []
    for tokens in doc_tokens:
        tf = {}
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1
        doc_tfs.append(tf)

    # Document frequency for each query term
    df = {}
    for term in set(query_tokens):
        df[term] = sum(1 for tf in doc_tfs if term in tf)

    k1 = 1.5
    b = 0.75

    scores = []
    for i in range(N):
        score = 0.0
        tf = doc_tfs[i]
        dl = doc_lengths[i]
        for term in query_tokens:
            if term not in tf:
                continue
            n = df.get(term, 0)
            # IDF with standard BM25 (non-negative) formulation
            idf = math.log((N - n + 0.5) / (n + 0.5) + 1.0)
            freq = tf[term]
            denom = freq + k1 * (1.0 - b + b * (dl / avgdl)) if avgdl > 0 else freq + k1
            score += idf * (freq * (k1 + 1.0)) / denom
        scores.append(score)

    # Sort by score descending, ties broken by original index (stable sort)
    order = sorted(range(N), key=lambda i: (-scores[i], i))
    return order[:k]
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:146` · Started `2026-12-11T20:16:11.520284+00:00` · Exit code `0`

```python
import math
from collections import Counter


def _tokenize(text):
    """Lowercase and split on whitespace."""
    return text.lower().split()


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query.

    Args:
        query: Query string.
        documents: List of document strings.
        k: Number of top results to return.

    Returns:
        A list of the zero-based indices of the top k documents,
        ordered by descending BM25 score. Ties are broken by the
        original input order of the documents.
    """
    k = int(k)
    if k <= 0 or not documents:
        return []
    k = min(k, len(documents))

    tokenized = [_tokenize(doc) for doc in documents]
    doc_freqs = [Counter(tokens) for tokens in tokenized]
    doc_lens = [len(tokens) for tokens in tokenized]

    n = len(tokenized)
    avgdl = (sum(doc_lens) / n) if n else 0.0

    # Document frequency for each term.
    df = Counter()
    for freqs in doc_freqs:
        for term in freqs:
            df[term] += 1

    # BM25 parameters.
    k1 = 1.5
    b = 0.75

    query_terms = _tokenize(query)

    scored = []
    for i, freqs in enumerate(doc_freqs):
        dl = doc_lens[i]
        if avgdl > 0:
            length_norm = dl / avgdl
        else:
            length_norm = 1.0
        norm = k1 * (1.0 - b + b * length_norm)

        score = 0.0
        for term in query_terms:
            tf = freqs.get(term)
            if not tf:
                continue
            d = df[term]
            # Smoothed IDF (always >= 0).
            idf = math.log(1.0 + (n - d + 0.5) / (d + 0.5))
            score += idf * (tf * (k1 + 1.0)) / (tf + norm)

        scored.append((score, i))

    # Sort by descending score; ties keep original input order.
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [i for _, i in scored[:k]]
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:147` · Started `2026-12-11T20:16:38.243677+00:00` · Exit code `0`

```python
import math
from collections import Counter


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to query and return zero-based
    indices of the top k documents. Ties are broken by original input order.

    Tokenization: lowercase and split on whitespace.
    """
    if k <= 0 or not documents:
        return []

    def tokenize(text):
        return str(text).lower().split()

    k1 = 1.5
    b = 0.75

    doc_tokens = [tokenize(doc) for doc in documents]
    doc_lens = [len(tokens) for tokens in doc_tokens]
    N = len(documents)
    avgdl = sum(doc_lens) / N if N else 0.0

    doc_counters = [Counter(tokens) for tokens in doc_tokens]

    # Document frequency per query term
    df = {}
    for term in set(tokenize(query)):
        df[term] = sum(1 for counter in doc_counters if term in counter)

    scores = []
    for i in range(N):
        score = 0.0
        counter = doc_counters[i]
        dl = doc_lens[i]
        denom_len = k1 * (1 - b + b * (dl / avgdl)) if avgdl > 0 else k1
        for term, qcount in Counter(tokenize(query)).items():
            tf = counter.get(term, 0)
            if tf == 0:
                continue
            n = df.get(term, 0)
            idf = math.log(1.0 + (N - n + 0.5) / (n + 0.5))
            score += idf * (tf * (k1 + 1)) / (tf + denom_len) * qcount
        scores.append(score)

    # Stable sort: descending score, ties broken by original input order
    order = sorted(range(N), key=lambda i: (-scores[i], i))
    return order[:k]
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:148` · Started `2026-12-11T20:16:44.562483+00:00` · Exit code `0`

```python
import math
from collections import Counter


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query.

    Args:
        query: query string
        documents: list of document strings
        k: number of top indices to return

    Returns:
        Zero-based indices of the top k documents, ordered by descending
        BM25 score. Ties are broken by original input order.
    """
    if k <= 0 or not documents:
        return []

    k = min(k, len(documents))

    def tokenize(text):
        return text.lower().split()

    query_tokens = tokenize(query)
    tokenized_docs = [tokenize(doc) for doc in documents]

    # Document lengths
    doc_lens = [len(tokens) for tokens in tokenized_docs]
    avgdl = sum(doc_lens) / len(doc_lens) if doc_lens else 0.0

    # Term frequencies per document
    term_freqs = [Counter(tokens) for tokens in tokenized_docs]

    # Document frequency per term
    df = Counter()
    for tf in term_freqs:
        for term in tf:
            df[term] += 1

    n = len(documents)
    k1 = 1.5
    b = 0.75

    scores = []
    for i, tf in enumerate(term_freqs):
        score = 0.0
        dl = doc_lens[i]
        for term in query_tokens:
            freq = tf.get(term, 0)
            if freq == 0:
                continue
            n_q = df.get(term, 0)
            idf = math.log(1 + (n - n_q + 0.5) / (n_q + 0.5))
            denom = freq + k1 * (1 - b + b * dl / avgdl) if avgdl > 0 else freq + k1
            score += idf * freq * (k1 + 1) / denom
        scores.append(score)

    # Sort by descending score; ties broken by original index (stable sort)
    ranked = sorted(range(n), key=lambda i: (-scores[i], i))
    return ranked[:k]
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:149` · Started `2026-12-11T20:16:51.732316+00:00` · Exit code `0`

```python
import math
from collections import Counter


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query and return the
    zero-based indices of the top k documents.

    Ties are broken by original input order (lower index wins).
    """
    def tokenize(text):
        return str(text).lower().split()

    n_docs = len(documents)
    if n_docs == 0 or k <= 0:
        return []

    query_terms = tokenize(query)
    doc_tokens = [tokenize(doc) for doc in documents]
    doc_counts = [Counter(tokens) for tokens in doc_tokens]
    doc_lengths = [len(tokens) for tokens in doc_tokens]
    avgdl = sum(doc_lengths) / n_docs if n_docs else 0.0

    # BM25 parameters (standard defaults)
    k1 = 1.5
    b = 0.75

    # Document frequency for each unique query term
    df = {}
    for term in set(query_terms):
        df[term] = sum(1 for counts in doc_counts if term in counts)

    # Precompute IDF using the standard BM25 (Okapi) formulation
    idf = {
        term: math.log((n_docs - freq + 0.5) / (freq + 0.5) + 1.0)
        for term, freq in df.items()
    }

    scores = []
    for i in range(n_docs):
        score = 0.0
        counts = doc_counts[i]
        dl = doc_lengths[i]
        norm = k1 * (1.0 - b + b * (dl / avgdl)) if avgdl > 0 else k1
        for term in query_terms:
            tf = counts.get(term, 0)
            if tf == 0:
                continue
            score += idf[term] * (tf * (k1 + 1.0)) / (tf + norm)
        scores.append(score)

    # Sort by descending score; ties broken by original index (stable)
    order = sorted(range(n_docs), key=lambda i: (-scores[i], i))
    return order[:k]
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:150` · Started `2026-12-11T20:17:01.452873+00:00` · Exit code `0`

```python
import math
from collections import Counter


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query.

    Args:
        query: The query string.
        documents: A list of document strings.
        k: Number of top results to return.

    Returns:
        A list of zero-based indices of the top-k documents, ordered by
        descending BM25 score. Ties are broken by original input order.
    """
    if not documents or k <= 0:
        return []

    k = min(k, len(documents))

    def tokenize(text):
        return text.lower().split()

    query_tokens = tokenize(query)
    tokenized_docs = [tokenize(doc) for doc in documents]
    doc_freqs = [Counter(tokens) for tokens in tokenized_docs]
    doc_lengths = [len(tokens) for tokens in tokenized_docs]

    n_docs = len(documents)
    avg_dl = (sum(doc_lengths) / n_docs) if n_docs else 0.0

    # Document frequency per query term
    df = {term: sum(1 for cf in doc_freqs if cf.get(term, 0) > 0)
          for term in set(query_tokens)}

    k1 = 1.5
    b = 0.75

    scores = []
    for i, cf in enumerate(doc_freqs):
        score = 0.0
        dl = doc_lengths[i]
        for term in query_tokens:
            tf = cf.get(term, 0)
            if tf == 0:
                continue
            idf = math.log(1.0 + (n_docs - df[term] + 0.5) / (df[term] + 0.5))
            denom = tf + k1 * (1.0 - b + b * dl / avg_dl if avg_dl else 1.0)
            score += idf * (tf * (k1 + 1.0)) / denom
        scores.append(score)

    # Sort by descending score; ties broken by original index (stable sort)
    ranked = sorted(range(n_docs), key=lambda i: (-scores[i], i))
    return ranked[:k]
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:151` · Started `2026-12-11T20:17:09.373218+00:00` · Exit code `0`

```python
import math


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query and return the zero-based
    indices of the top k documents.

    Tokenization: lowercase and split on whitespace.
    Ties are broken by original input order (stable sort).
    """
    if k <= 0 or not documents:
        return []

    k1 = 1.5
    b = 0.75

    def tokenize(text):
        return str(text).lower().split()

    query_terms = tokenize(query)
    doc_tokens = [tokenize(doc) for doc in documents]
    doc_lengths = [len(tokens) for tokens in doc_tokens]
    n_docs = len(documents)
    avgdl = (sum(doc_lengths) / n_docs) if n_docs > 0 else 0.0

    # Term frequencies per document
    doc_tfs = []
    for tokens in doc_tokens:
        tf = {}
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1
        doc_tfs.append(tf)

    # Document frequency for each query term
    df = {}
    for term in set(query_terms):
        df[term] = sum(1 for tf in doc_tfs if term in tf)

    # BM25 idf (always non-negative variant)
    idf = {}
    for term in set(query_terms):
        idf[term] = math.log((n_docs - df[term] + 0.5) / (df[term] + 0.5) + 1.0)

    scores = []
    for i in range(n_docs):
        tf = doc_tfs[i]
        dl = doc_lengths[i]
        denom_norm = k1 * (1.0 - b + b * (dl / avgdl)) if avgdl > 0 else k1
        score = 0.0
        for term in query_terms:
            f = tf.get(term, 0)
            if f == 0:
                continue
            score += idf[term] * (f * (k1 + 1.0)) / (f + denom_norm)
        scores.append(score)

    # Stable sort by descending score preserves original order on ties.
    order = sorted(range(n_docs), key=lambda i: (-scores[i], i))
    return order[:k]
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:152` · Started `2026-12-11T20:17:18.263212+00:00` · Exit code `0`

```python
import math
import re


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query and return the indices
    of the top k documents (zero-based), breaking ties by original order.
    """
    if k <= 0 or not documents:
        return []

    def tokenize(text):
        return re.split(r"\s+", text.lower())

    # Tokenize query and documents
    query_tokens = tokenize(query)
    doc_tokens = [tokenize(d) for d in documents]

    # Document lengths and average document length
    doc_lens = [len(toks) for toks in doc_tokens]
    avgdl = sum(doc_lens) / len(doc_lens) if doc_lens else 0.0

    # Document frequency for each term
    df = {}
    for toks in doc_tokens:
        for term in set(toks):
            df[term] = df.get(term, 0) + 1

    N = len(documents)
    k1 = 1.5
    b = 0.75

    scores = []
    for idx, toks in enumerate(doc_tokens):
        tf_counts = {}
        for t in toks:
            tf_counts[t] = tf_counts.get(t, 0) + 1

        score = 0.0
        dl = doc_lens[idx]
        for term in query_tokens:
            f = tf_counts.get(term, 0)
            if f == 0:
                continue
            n = df.get(term, 0)
            idf = math.log(1 + (N - n + 0.5) / (n + 0.5))
            denom = f + k1 * (1 - b + b * dl / avgdl) if avgdl else f + k1
            score += idf * (f * (k1 + 1)) / denom
        scores.append(score)

    # Sort by score descending; stable sort keeps original order for ties
    ranked = sorted(range(N), key=lambda i: (-scores[i], i))

    return ranked[:k]
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:153` · Started `2026-12-11T20:17:27.559445+00:00` · Exit code `0`

```python
import math


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query and return zero-based
    indices of the top k, breaking ties by original input order.
    """
    def tokenize(text):
        return text.lower().split()

    k1 = 1.5
    b = 0.75
    n = len(documents)

    tokenized_docs = [tokenize(doc) for doc in documents]
    doc_lens = [len(tokens) for tokens in tokenized_docs]
    avgdl = (sum(doc_lens) / n) if n > 0 else 0.0

    # Document frequency for each term.
    df = {}
    for tokens in tokenized_docs:
        for term in set(tokens):
            df[term] = df.get(term, 0) + 1

    query_terms = tokenize(query)

    scores = []
    for i, tokens in enumerate(tokenized_docs):
        tf = {}
        for term in tokens:
            tf[term] = tf.get(term, 0) + 1

        score = 0.0
        for term in query_terms:
            if term not in tf:
                continue
            idf = math.log((n - df[term] + 0.5) / (df[term] + 0.5) + 1)
            if avgdl > 0:
                denom = tf[term] + k1 * (1 - b + b * (doc_lens[i] / avgdl))
            else:
                denom = tf[term]
            score += idf * (tf[term] * (k1 + 1)) / denom
        scores.append(score)

    # Sort by descending score, then by original index (stable tie-break).
    ranked_indices = sorted(range(n), key=lambda i: (-scores[i], i))
    return ranked_indices[:k]
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:154` · Started `2026-12-11T20:17:38.129756+00:00` · Exit code `0`

```python
import math
from collections import Counter


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query.

    Tokenization: lowercase + split on whitespace.
    Ties are broken by original input order.
    Returns the zero-based indices of the top k documents.
    """
    def tokenize(text):
        return text.lower().split()

    if k <= 0 or not documents:
        return []

    query_tokens = tokenize(query)
    doc_tokens = [tokenize(doc) for doc in documents]

    N = len(doc_tokens)
    total_len = sum(len(d) for d in doc_tokens)
    avgdl = total_len / N if N else 0.0

    # Document frequency per term (count each doc at most once per term)
    df = Counter()
    for tokens in doc_tokens:
        for term in set(tokens):
            df[term] += 1

    k1 = 1.5
    b = 0.75

    scores = []
    for idx, tokens in enumerate(doc_tokens):
        tf = Counter(tokens)
        dl = len(tokens)
        score = 0.0
        for term in query_tokens:
            freq = tf.get(term, 0)
            if freq == 0:
                continue
            n_q = df.get(term, 0)
            if n_q == 0:
                continue
            idf = math.log(1.0 + (N - n_q + 0.5) / (n_q + 0.5))
            if avgdl > 0:
                denom = freq + k1 * (1.0 - b + b * dl / avgdl)
            else:
                denom = freq + k1
            score += idf * freq * (k1 + 1.0) / denom
        scores.append((score, idx))

    # Stable sort on descending score -> ties keep original input order
    scores.sort(key=lambda item: -item[0])

    return [idx for _, idx in scores[:k]]
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:155` · Started `2026-12-11T20:17:59.929388+00:00` · Exit code `0`

```python
import math


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query.

    Tokenization: lowercase and split on whitespace.
    Ties are broken by original input order (stable sort).

    Returns the zero-based indices of the top k documents,
    ordered from most relevant to least relevant.
    """
    if k <= 0 or not documents:
        return []

    k1 = 1.5
    b = 0.75

    # Tokenize query and documents
    query_terms = query.lower().split()
    doc_terms = [doc.lower().split() for doc in documents]

    n_docs = len(documents)
    doc_lengths = [len(terms) for terms in doc_terms]
    avgdl = sum(doc_lengths) / n_docs if n_docs else 0.0

    # Document frequencies for each query term
    df = {}
    for term in set(query_terms):
        df[term] = sum(1 for terms in doc_terms if term in terms)

    # Term frequencies per document (only for query terms)
    tf = []
    for terms in doc_terms:
        counts = {}
        for term in terms:
            if term in df:
                counts[term] = counts.get(term, 0) + 1
        tf.append(counts)

    # BM25 scores
    scores = []
    for i in range(n_docs):
        score = 0.0
        dl = doc_lengths[i]
        norm = k1 * (1 - b + b * (dl / avgdl)) if avgdl > 0 else 0.0
        for term in query_terms:
            term_tf = tf[i].get(term, 0)
            if term_tf == 0:
                continue
            idf = math.log(1.0 + (n_docs - df[term] + 0.5) / (df[term] + 0.5))
            score += idf * (term_tf * (k1 + 1)) / (term_tf + norm)
        scores.append(score)

    # Stable sort by descending score; ties keep original input order
    order = sorted(range(n_docs), key=lambda i: (-scores[i], i))

    return order[:k]
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:156` · Started `2026-12-11T20:18:07.226876+00:00` · Exit code `0`

```python
import math
from collections import Counter


def rank_passages(query, documents, k):
    """Rank documents by BM25 relevance to the query.

    Tokenization: lowercase and split on whitespace.
    Ties are broken by original input order (stable sort).

    Returns the zero-based indices of the top k documents.
    """
    if k <= 0 or not documents:
        return []

    k = min(k, len(documents))

    def tokenize(text):
        return str(text).lower().split()

    query_tokens = tokenize(query)
    tokenized_docs = [tokenize(doc) for doc in documents]

    n = len(tokenized_docs)
    doc_freqs = [Counter(toks) for toks in tokenized_docs]
    doc_lens = [len(toks) for toks in tokenized_docs]
    avg_dl = (sum(doc_lens) / n) if n else 0.0

    # Document frequency for each query term
    df = {t: sum(1 for freqs in doc_freqs if t in freqs)
          for t in set(query_tokens)}

    k1 = 1.5
    b = 0.75

    scores = []
    for i, freqs in enumerate(doc_freqs):
        score = 0.0
        dl = doc_lens[i]
        for term in query_tokens:
            tf = freqs.get(term, 0)
            if tf == 0:
                continue
            idf = math.log(1.0 + (n - df[term] + 0.5) / (df[term] + 0.5))
            denom = tf + k1 * (1.0 - b + b * dl / avg_dl) if avg_dl else tf + k1
            score += idf * (tf * (k1 + 1.0)) / denom
        scores.append(score)

    # Stable sort: ties keep original input order
    ranked = sorted(range(n), key=lambda i: (-scores[i], i))
    return ranked[:k]
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "garden basil",
      [
        "basil grows in a sunny garden",
        "the garden has mint",
        "indoor herbs"
      ],
      2
    ]
  }
]
```

## ai-02

### Task description

```text
Implement rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]. Return the IDs of the top k same-dimension vectors by descending cosine similarity to the query. Treat similarity involving a zero vector as 0 and break ties by original dictionary order.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]. Return the IDs of the top k same-dimension vectors by descending cosine similarity to the query. Treat similarity involving a zero vector as 0 and break ties by original dictionary order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]. Return the IDs of the top k same-dimension vectors by descending cosine similarity to the query. Treat similarity involving a zero vector as 0 and break ties by original dictionary order.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:157` · Started `2026-12-11T20:18:15.702854+00:00` · Exit code `0`

```python
import math


def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    """Return IDs of the top k vectors by descending cosine similarity to query.

    Similarity with a zero vector (either side) is treated as 0.
    Ties are broken by original dictionary order.
    """
    def cosine(a: list[float], b: list[float]) -> float:
        if len(a) != len(b):
            raise ValueError("dimension mismatch")
        dot = 0.0
        norm_a = 0.0
        norm_b = 0.0
        for x, y in zip(a, b):
            dot += x * y
            norm_a += x * x
            norm_b += y * y
        if norm_a == 0.0 or norm_b == 0.0:
            return 0.0
        return dot / (math.sqrt(norm_a) * math.sqrt(norm_b))

    scored = []
    for index, (embedder_id, vector) in enumerate(embeddings.items()):
        similarity = cosine(query, vector)
        scored.append((-similarity, index, embedder_id))

    scored.sort(key=lambda item: (item[0], item[1]))

    return [embedder_id for _, _, embedder_id in scored[:max(k, 0)]]
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:158` · Started `2026-12-11T20:18:20.430420+00:00` · Exit code `0`

```python
import math


def rank_embeddings(
    query: list[float],
    embeddings: dict[str, list[float]],
    k: int,
) -> list[str]:
    """Return IDs of the top k same-dimension vectors by descending cosine similarity.

    Candidates whose dimension differs from the query are skipped. A zero query
    or a zero candidate vector scores 0.0. Ties are broken by the original
    insertion order of ``embeddings``.
    """
    if k <= 0:
        return []

    q_norm_sq = sum(x * x for x in query)

    scored: list[tuple[float, int, str]] = []
    for order, (vec_id, vec) in enumerate(embeddings.items()):
        if len(vec) != len(query):
            continue
        v_norm_sq = sum(x * x for x in vec)
        if q_norm_sq == 0.0 or v_norm_sq == 0.0:
            sim = 0.0
        else:
            dot = sum(a * b for a, b in zip(query, vec))
            sim = dot / (math.sqrt(q_norm_sq) * math.sqrt(v_norm_sq))
        scored.append((-sim, order, vec_id))

    # Sort key: descending similarity, then original dictionary order.
    scored.sort()
    return [vec_id for _, _, vec_id in scored[:k]]
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:159` · Started `2026-12-11T20:18:54.102549+00:00` · Exit code `0`

```python
import math


def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    """Return the IDs of the top k same-dimension vectors by descending
    cosine similarity to the query.

    - Vectors whose dimension differs from the query are ignored.
    - Similarity involving a zero vector is treated as 0.
    - Ties are broken by original dictionary order (stable sort).
    """
    q_norm = math.sqrt(sum(x * x for x in query))

    scored = []
    for idx, (vec_id, vec) in enumerate(embeddings.items()):
        if len(vec) != len(query):
            continue
        v_norm = math.sqrt(sum(x * x for x in vec))
        if q_norm == 0 or v_norm == 0:
            similarity = 0.0
        else:
            dot = sum(q * v for q, v in zip(query, vec))
            similarity = dot / (q_norm * v_norm)
        scored.append((idx, vec_id, similarity))

    # Sort by descending similarity, ties broken by original dictionary order.
    scored.sort(key=lambda t: (-t[2], t[0]))

    return [vec_id for _, vec_id, _ in scored[:k]]
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:160` · Started `2026-12-11T20:18:58.982938+00:00` · Exit code `0`

```python
def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    """Return the IDs of the top k same-dimension vectors by descending cosine
    similarity to the query.

    - Only vectors whose dimension matches the query's dimension are considered.
    - Similarity involving a zero vector (query or candidate) is treated as 0.
    - Ties are broken by the original insertion order of ``embeddings``.
    - If ``k`` is non-positive, an empty list is returned.
    """
    if k <= 0:
        return []

    dim = len(query)

    def dot(a: list[float], b: list[float]) -> float:
        return sum(x * y for x, y in zip(a, b))

    def norm(a: list[float]) -> float:
        return dot(a, a) ** 0.5

    query_norm = norm(query)

    scored: list[tuple[int, float]] = []
    for index, (vector_id, vector) in enumerate(embeddings.items()):
        if len(vector) != dim:
            continue
        if query_norm == 0.0:
            similarity = 0.0
        else:
            vector_norm = norm(vector)
            similarity = 0.0 if vector_norm == 0.0 else dot(query, vector) / (query_norm * vector_norm)
        scored.append((index, similarity))

    # Descending similarity; ties resolved by original dictionary order.
    scored.sort(key=lambda item: (-item[1], item[0]))

    ordered_ids = [vector_id for vector_id in embeddings]
    return [ordered_ids[index] for index, _ in scored[:k]]
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:161` · Started `2026-12-11T20:19:11.382122+00:00` · Exit code `0`

```python
import math
from typing import Dict, List


def rank_embeddings(query: List[float], embeddings: Dict[str, List[float]], k: int) -> List[str]:
    """Return IDs of the top k embeddings by descending cosine similarity to query.

    Vectors whose dimension differs from the query are skipped. Similarity
    involving a zero vector is treated as 0. Ties are broken by original
    dictionary order (stable sort).
    """
    q_dim = len(query)
    q_norm = math.sqrt(sum(x * x for x in query))

    def cosine(vec: List[float]) -> float:
        if len(vec) != q_dim:
            return None
        v_norm = math.sqrt(sum(x * x for x in vec))
        if q_norm == 0.0 or v_norm == 0.0:
            return 0.0
        dot = sum(q * v for q, v in zip(query, vec))
        return dot / (q_norm * v_norm)

    scored = []
    for i, (emb_id, vec) in enumerate(embeddings.items()):
        sim = cosine(vec)
        if sim is None:
            continue
        scored.append((i, emb_id, sim))

    scored.sort(key=lambda item: (-item[2], item[0]))
    return [emb_id for _, emb_id, _ in scored[:max(k, 0)]]
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:162` · Started `2026-12-11T20:19:16.460023+00:00` · Exit code `0`

```python
def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    """Return the IDs of the top-k same-dimension vectors by descending
    cosine similarity to ``query``.

    * Vectors whose length differs from the query are ignored.
    * Similarity involving a zero vector (query or candidate) is 0.0.
    * Ties are broken by the original insertion order of ``embeddings``.
    """
    q_dim = len(query)
    if k <= 0 or q_dim == 0:
        return []

    query_norm = sum(x * x for x in query) ** 0.5

    scored: list[tuple[int, str, float]] = []
    for index, (vec_id, vector) in enumerate(embeddings.items()):
        if len(vector) != q_dim:
            continue  # dimension mismatch: not comparable

        vec_norm = sum(x * x for x in vector) ** 0.5
        if query_norm == 0.0 or vec_norm == 0.0:
            similarity = 0.0
        else:
            dot = sum(q * v for q, v in zip(query, vector))
            similarity = dot / (query_norm * vec_norm)

        scored.append((index, vec_id, similarity))

    # Sort by descending similarity; original order breaks ties.
    scored.sort(key=lambda item: (-item[2], item[0]))

    return [vec_id for _, vec_id, _ in scored[:k]]
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:163` · Started `2026-12-11T20:19:27.156852+00:00` · Exit code `0`

```python
import math


def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    def cosine(a: list[float], b: list[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = math.sqrt(sum(x * x for x in a))
        norm_b = math.sqrt(sum(y * y for y in b))
        if norm_a == 0.0 or norm_b == 0.0:
            return 0.0
        return dot / (norm_a * norm_b)

    scored = [(cosine(query, vec), idx, vid) for idx, (vid, vec) in enumerate(embeddings.items()) if len(vec) == len(query)]
    scored.sort(key=lambda t: (-t[0], t[1]))
    return [vid for _, _, vid in scored[:k]]
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:164` · Started `2026-12-11T20:19:30.602267+00:00` · Exit code `0`

```python
import math


def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    """Return the IDs of the top k same-dimension vectors by descending cosine
    similarity to the query.

    - Only vectors whose length equals len(query) are considered.
    - Similarity involving a zero vector (query or candidate) is defined as 0.
    - Ties are broken by the original insertion order of ``embeddings``.
    - ``k <= 0`` yields an empty list; ``k`` larger than the candidate count
      returns all candidates.
    """
    if k <= 0:
        return []

    dim = len(query)

    # Precompute the query norm once (exact zero check for the zero vector).
    query_norm_sq = sum(x * x for x in query)
    query_norm = math.sqrt(query_norm_sq) if query_norm_sq != 0.0 else 0.0

    # Collect (similarity, id) pairs in original dictionary order.
    scored: list[tuple[float, str]] = []
    for emb_id, vec in embeddings.items():
        if len(vec) != dim:
            continue  # skip different-dimension vectors

        if query_norm == 0.0:
            sim = 0.0
        else:
            vec_norm_sq = sum(x * x for x in vec)
            if vec_norm_sq == 0.0:
                sim = 0.0  # zero candidate vector
            else:
                dot = sum(a * b for a, b in zip(query, vec))
                sim = dot / (query_norm * math.sqrt(vec_norm_sq))

        scored.append((sim, emb_id))

    # Stable sort by descending similarity: equal similarities retain the
    # original dictionary (insertion) order, which breaks ties as required.
    scored.sort(key=lambda pair: -pair[0])

    return [emb_id for _, emb_id in scored[:k]]
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:165` · Started `2026-12-11T20:19:50.509507+00:00` · Exit code `0`

```python
import math
from typing import Dict, List


def rank_embeddings(query: List[float], embeddings: Dict[str, List[float]], k: int) -> List[str]:
    """Return the IDs of the top k embeddings by descending cosine similarity to the query.

    Vectors whose dimension differs from the query are ignored. Zero vectors
    (or zero query) yield a similarity of 0. Ties are broken by original
    dictionary insertion order via a stable sort.
    """
    def cosine(a: List[float], b: List[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = math.sqrt(sum(x * x for x in a))
        norm_b = math.sqrt(sum(y * y for y in b))
        if norm_a == 0.0 or norm_b == 0.0:
            return 0.0
        return dot / (norm_a * norm_b)

    scored = [
        (emb_id, cosine(query, vec))
        for emb_id, vec in embeddings.items()
        if len(vec) == len(query)
    ]

    # Stable sort: descending similarity, ties keep original dictionary order.
    scored.sort(key=lambda item: -item[1])

    return [emb_id for emb_id, _ in scored[:k]]
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:166` · Started `2026-12-11T20:19:56.611642+00:00` · Exit code `0`

```python
import math


def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    # Return ids of the top-k same-dimension vectors ranked by descending
    # cosine similarity to the query. Zero-vector similarities count as 0 and
    # ties are broken by the original dictionary insertion order.
    if k <= 0:
        return []

    dim = len(query)
    query_norm = math.sqrt(sum(x * x for x in query))

    scored = []  # tuples of (similarity, original order, id)
    for order, (key, vector) in enumerate(embeddings.items()):
        if len(vector) != dim:
            continue  # skip vectors whose dimension differs from the query
        vector_norm = math.sqrt(sum(x * x for x in vector))
        if query_norm == 0.0 or vector_norm == 0.0:
            similarity = 0.0
        else:
            dot = sum(a * b for a, b in zip(query, vector))
            similarity = dot / (query_norm * vector_norm)
        scored.append((similarity, order, key))

    # Sort descending by similarity; the explicit order index breaks ties so
    # that equal similarities keep their original dictionary order.
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [key for _, _, key in scored[:k]]
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:167` · Started `2026-12-11T20:20:39.605185+00:00` · Exit code `0`

```python
def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    """Return the IDs of the top k vectors in `embeddings` ranked by descending
    cosine similarity to `query`.

    - Vectors of mismatched dimension are skipped.
    - Similarity involving a zero vector (query or candidate) is treated as 0.
    - Ties are broken by original dictionary order (stable sort).
    """
    def _dot(a: list[float], b: list[float]) -> float:
        return sum(x * y for x, y in zip(a, b))

    def _norm(a: list[float]) -> float:
        return sum(x * x for x in a) ** 0.5

    q_dim = len(query)
    q_norm = _norm(query)

    scored = []
    for idx, (emb_id, vec) in enumerate(embeddings.items()):
        if len(vec) != q_dim:
            continue
        v_norm = _norm(vec)
        if q_norm == 0.0 or v_norm == 0.0:
            sim = 0.0
        else:
            sim = _dot(query, vec) / (q_norm * v_norm)
        scored.append((idx, emb_id, sim))

    # Stable sort keeps original dictionary order for ties.
    scored.sort(key=lambda t: -t[2])

    return [emb_id for _, emb_id, _ in scored[:max(k, 0)]]
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:168` · Started `2026-12-11T20:20:45.847557+00:00` · Exit code `0`

```python
def rank_embeddings(query: list[float], embeddings: dict[str, list[float]], k: int) -> list[str]:
    """Return the IDs of the top k same-dimension vectors by descending cosine
    similarity to the query.

    - Vectors whose dimension does not match the query are ignored.
    - Similarity involving a zero vector (query or candidate) is treated as 0.
    - Ties are broken by the original insertion order of ``embeddings``.
    - The result is truncated to the first ``k`` IDs (fewer if fewer match).
    """
    if k <= 0 or not embeddings:
        return []

    dim = len(query)

    def dot(a: list[float], b: list[float]) -> float:
        return sum(x * y for x, y in zip(a, b))

    def norm(a: list[float]) -> float:
        return sum(x * x for x in a) ** 0.5

    q_norm = norm(query)

    scored: list[tuple[float, int, str]] = []
    for order, (emb_id, vec) in enumerate(embeddings.items()):
        if len(vec) != dim:
            continue
        v_norm = norm(vec)
        if q_norm == 0.0 or v_norm == 0.0:
            sim = 0.0
        else:
            sim = dot(query, vec) / (q_norm * v_norm)
        scored.append((sim, order, emb_id))

    # Sort by descending similarity; stable sort keeps original dictionary
    # order for equal similarities (the explicit order key guarantees this).
    scored.sort(key=lambda t: (-t[0], t[1]))

    return [emb_id for _, _, emb_id in scored[:k]]
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        1,
        0,
        0.5
      ],
      {
        "a": [
          1,
          0.2,
          0.5
        ],
        "b": [
          0,
          1,
          0
        ],
        "c": [
          1,
          1,
          1
        ]
      },
      2
    ]
  }
]
```

## ai-03

### Task description

```text
Implement chunk_words(text: str, size: int, overlap: int) -> list[str]. Split on whitespace and return consecutive chunks of at most size words joined by single spaces. Start each new chunk size minus overlap words after the previous chunk starts. Stop after the first chunk that reaches the last word. Inputs satisfy 0 <= overlap < size.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement chunk_words(text: str, size: int, overlap: int) -> list[str]. Split on whitespace and return consecutive chunks of at most size words joined by single spaces. Start each new chunk size minus overlap words after the previous chunk starts. Stop after the first chunk that reaches the last word. Inputs satisfy 0 <= overlap < size.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement chunk_words(text: str, size: int, overlap: int) -> list[str]. Split on whitespace and return consecutive chunks of at most size words joined by single spaces. Start each new chunk size minus overlap words after the previous chunk starts. Stop after the first chunk that reaches the last word. Inputs satisfy 0 <= overlap < size.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:169` · Started `2026-12-11T20:20:59.339997+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split text into overlapping chunks of at most `size` words.

    Words are obtained by splitting on whitespace. Each chunk contains
    at most `size` words joined by single spaces. Each new chunk starts
    `size - overlap` words after the start of the previous chunk.
    Stops after the first chunk that reaches the last word.
    """
    words = text.split()
    if not words:
        return []
    step = size - overlap
    chunks: list[str] = []
    start = 0
    n = len(words)
    while start < n:
        chunk = words[start:start + size]
        chunks.append(" ".join(chunk))
        if start + size >= n:
            break
        start += step
    return chunks
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:170` · Started `2026-12-11T20:21:04.766970+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    words = text.split()
    if size <= 0 or not words:
        return []
    step = size - overlap
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + size, len(words))
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        if end >= len(words):
            break
        start += step
    return chunks
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:171` · Started `2026-12-11T20:21:09.159750+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    words = text.split()
    if not words:
        return []
    step = size - overlap
    chunks = []
    start = 0
    while start < len(words):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
        start += step
    return chunks
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:172` · Started `2026-12-11T20:21:15.968120+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split *text* into overlapping word chunks.

    The text is split on whitespace. Consecutive chunks start ``size - overlap``
    words after the previous chunk's start, each chunk holds at most ``size``
    words joined by single spaces, and iteration stops after the first chunk
    that reaches the last word.

    Precondition: 0 <= overlap < size.
    """
    words = text.split()
    if not words:
        return []

    step = size - overlap
    total = len(words)
    chunks: list[str] = []
    start = 0

    while True:
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= total:
            break
        start += step

    return chunks
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:173` · Started `2026-12-11T20:21:30.126821+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split text into overlapping chunks of at most `size` words.

    Words are obtained by splitting on whitespace. Each chunk is joined by
    single spaces. Each new chunk starts `size - overlap` words after the
    start of the previous chunk. Chunking stops after the first chunk that
    reaches the last word.
    """
    words = text.split()
    if not words:
        return []

    chunks: list[str] = []
    start = 0
    n = len(words)
    step = size - overlap
    while True:
        chunk = words[start:start + size]
        chunks.append(" ".join(chunk))
        if start + size >= n:
            break
        start += step
    return chunks
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:174` · Started `2026-12-11T20:21:34.059102+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split ``text`` into overlapping chunks of at most ``size`` words.

    Words are separated by whitespace.  The first chunk starts at the first
    word, and each subsequent chunk starts ``size - overlap`` words after the
    start of the previous chunk.  Processing stops after the first chunk that
    reaches the last word.

    Args:
        text: The whitespace-separated input text.
        size: Maximum number of words per chunk (must be > 0).
        overlap: Number of words carried over between chunks
            (0 <= overlap < size).

    Returns:
        A list of chunks, each joined by single spaces.
    """
    words = text.split()
    if not words:
        return []

    step = size - overlap
    chunks = []
    start = 0
    total = len(words)

    while start < total:
        end = min(start + size, total)
        chunks.append(" ".join(words[start:end]))
        if end >= total:  # first chunk reaching the last word stops the loop
            break
        start += step

    return chunks
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:175` · Started `2026-12-11T20:21:39.945164+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split text on whitespace into overlapping chunks of at most `size` words.

    Each new chunk starts `size - overlap` words after the previous chunk's
    start. Stops after the first chunk that reaches the last word.
    """
    words = text.split()
    if not words:
        return []

    step = size - overlap
    chunks: list[str] = []
    start = 0
    while True:
        chunk = words[start:start + size]
        chunks.append(" ".join(chunk))
        # Stop after the first chunk that reaches the last word.
        if start + size >= len(words):
            break
        start += step
    return chunks
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:176` · Started `2026-12-11T20:21:44.801087+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split *text* on whitespace into chunks of at most *size* words.

    Each chunk starts ``size - overlap`` words after the start of the
    previous chunk, and the loop stops after the first chunk that
    reaches the last word.  Chunks are returned as strings with words
    joined by single spaces.

    Args:
        text:        The input text to chunk.
        size:        Maximum number of words per chunk.
        overlap:     Number of words each chunk shares with the next.
                    Must satisfy ``0 <= overlap < size``.

    Returns:
        A list of chunk strings.  Empty if *text* has no words.
    """
    if not (0 <= overlap < size):
        raise ValueError("require 0 <= overlap < size")

    words = text.split()
    chunks: list[str] = []
    step = size - overlap
    start = 0

    while start < len(words):
        end = min(start + size, len(words))
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start += step

    return chunks
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:177` · Started `2026-12-11T20:21:54.076598+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split text into consecutive chunks of at most `size` words.

    Each new chunk starts `size - overlap` words after the previous chunk
    starts. Chunking stops after the first chunk that reaches the last word.
    """
    words = text.split()
    if not words:
        return []

    chunks: list[str] = []
    step = size - overlap
    start = 0
    while True:
        chunk = words[start:start + size]
        chunks.append(" ".join(chunk))
        # Stop after the first chunk that reaches the last word.
        if start + size >= len(words):
            break
        start += step
    return chunks
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:178` · Started `2026-12-11T20:21:58.562878+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split *text* into chunks of at most *size* words.

    The text is split on whitespace.  Consecutive chunks start
    ``size - overlap`` words after the previous chunk's start, and the
    loop stops after the first chunk that reaches the last word.

    Args:
        text:      The input text to chunk.
        size:      Maximum number of words per chunk (must be >= 1).
        overlap:   Number of words shared between chunk starts
                   (0 <= overlap < size).

    Returns:
        A list of chunks, each being its words joined by single spaces.
        An empty list is returned when *text* contains no words.
    """
    if size <= 0:
        raise ValueError("size must be a positive integer")
    if not (0 <= overlap < size):
        raise ValueError("overlap must satisfy 0 <= overlap < size")

    words = text.split()
    if not words:
        return []

    step = size - overlap
    chunks: list[str] = []
    start = 0
    total = len(words)

    while start < total:
        end = start + size
        chunks.append(" ".join(words[start:end]))
        if end >= total:
            # First chunk reaching the last word ends the process.
            break
        start += step

    return chunks
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:179` · Started `2026-12-11T20:22:10.986816+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    words = text.split()
    if not words:
        return []
    step = size - overlap
    chunks = []
    start = 0
    while True:
        chunk = words[start:start + size]
        chunks.append(" ".join(chunk))
        if start + len(chunk) >= len(words):
            break
        start += step
    return chunks
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:180` · Started `2026-12-11T20:22:14.646663+00:00` · Exit code `0`

```python
def chunk_words(text: str, size: int, overlap: int) -> list[str]:
    """Split *text* on whitespace and return chunks of at most *size* words.

    Each new chunk starts (size - overlap) words after the previous chunk's
    start, and iteration stops after the first chunk that reaches the last
    word.  The caller must guarantee 0 <= overlap < size.
    """
    words = text.split()
    if not words:
        return []
    if not (0 <= overlap < size):
        raise ValueError("overlap must satisfy 0 <= overlap < size")

    step = size - overlap
    chunks: list[str] = []
    start = 0
    while True:
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
        start += step
    return chunks
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "a small green plant grew beside the window",
      4,
      1
    ]
  }
]
```

## ai-04

### Task description

```text
Implement validate_model_json(response: str, required: dict[str, str]) -> dict. Parse a raw JSON object, optionally enclosed in a single Markdown code fence. Each required key must be present and match the declared type string, integer, boolean, array, or object. Booleans do not count as integers. Preserve additional keys and return the parsed object. Raise ValueError for invalid JSON or a schema mismatch.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | timeout | — | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | timeout | — | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | timeout | — | 0 |

### Exact prompts

#### Prompt 1

```text
Implement validate_model_json(response: str, required: dict[str, str]) -> dict. Parse a raw JSON object, optionally enclosed in a single Markdown code fence. Each required key must be present and match the declared type string, integer, boolean, array, or object. Booleans do not count as integers. Preserve additional keys and return the parsed object. Raise ValueError for invalid JSON or a schema mismatch.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement validate_model_json(response: str, required: dict[str, str]) -> dict. Parse a raw JSON object, optionally enclosed in a single Markdown code fence. Each required key must be present and match the declared type string, integer, boolean, array, or object. Booleans do not count as integers. Preserve additional keys and return the parsed object. Raise ValueError for invalid JSON or a schema mismatch.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:181` · Started `2026-12-11T20:22:24.657214+00:00` · Exit code `0`

````python
import json
import re


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse a raw JSON object from an LLM response and validate required keys.

    The response may be a bare JSON object or one enclosed in a single
    Markdown code fence (```json ... ``` or ``` ... ```).

    Args:
        response: Raw response text.
        required: Mapping of required key names to expected type names,
            one of "string", "integer", "boolean", "array", "object".

    Returns:
        The parsed JSON object (including any additional keys).

    Raises:
        ValueError: If the JSON is invalid or a required key is missing
            or has the wrong type.
    """
    if not isinstance(response, str):
        raise ValueError("Response must be a string")

    text = response.strip()

    # Strip a single enclosing Markdown code fence if present.
    fence_match = re.match(
        r"^```[a-zA-Z0-9_-]*\s*\n(.*?)\n?\s*```\s*$", text, re.DOTALL
    )
    if fence_match:
        text = fence_match.group(1).strip()

    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, ValueError) as exc:
        raise ValueError(f"Invalid JSON: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("Parsed JSON must be an object")

    def check_type(value, type_name: str) -> bool:
        """Check a value against a declared type name, with strict bool/int rules."""
        if type_name == "string":
            return isinstance(value, str)
        if type_name == "integer":
            return isinstance(value, int) and not isinstance(value, bool)
        if type_name == "boolean":
            return isinstance(value, bool)
        if type_name == "array":
            return isinstance(value, list)
        if type_name == "object":
            return isinstance(value, dict)
        raise ValueError(f"Unknown required type: {type_name!r}")

    for key, type_name in required.items():
        if key not in parsed:
            raise ValueError(f"Missing required key: {key}")
        if not check_type(parsed[key], type_name):
            raise ValueError(
                f"Key {key!r} does not match required type {type_name!r}"
            )

    return parsed
````

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:182` · Started `2026-12-11T20:22:33.873760+00:00` · Exit code `0`

`````python
"""Validation helper for raw model JSON responses."""

from __future__ import annotations

import json


def _strip_markdown_fence(text: str) -> str:
    """Remove an optional single Markdown code fence around *text*.

    A fence looks like ```` ```json ... ``` ```` or ```` ``` ... ``` ````.
    Text that is not fenced is returned unchanged (stripped).
    """
    stripped = text.strip()
    if not stripped.startswith("```"):
        return stripped
    if not stripped.endswith("```"):
        raise ValueError("unterminated Markdown code fence")
    first_newline = stripped.find("\n")
    if first_newline == -1:
        raise ValueError("unterminated Markdown code fence")
    body = stripped[first_newline + 1:]
    last_newline = body.rfind("\n")
    if last_newline == -1 or not body[last_newline + 1:].strip().startswith("```"):
        raise ValueError("unterminated Markdown code fence")
    return body[:last_newline].strip()


def _matches_type(value: object, type_name: str) -> bool:
    """Return True if *value* conforms to the declared type *type_name*."""
    if type_name == "string":
        return isinstance(value, str)
    if type_name == "integer":
        # bool subclasses int in Python, but a boolean is not an integer here.
        return isinstance(value, int) and not isinstance(value, bool)
    if type_name == "boolean":
        return isinstance(value, bool)
    if type_name == "array":
        return isinstance(value, list)
    if type_name == "object":
        return isinstance(value, dict)
    raise ValueError(f"unsupported type name: {type_name!r}")


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse a raw JSON object and validate it against *required*.

    ``response`` may optionally be wrapped in a single Markdown code fence.
    Every key in ``required`` must be present in the parsed object and its
    value must match the declared type string (one of ``"string"``,
    ``"integer"``, ``"boolean"``, ``"array"``, ``"object"``).  Booleans are
    not accepted where an integer is required.

    Additional keys are preserved and the parsed object is returned.

    Raises:
        ValueError: if the response is not valid JSON, is not a JSON object,
            or does not match the required schema.
    """
    if not isinstance(response, str):
        raise ValueError("response must be a string")
    if not isinstance(required, dict):
        raise ValueError("required must be a dict")

    text = _strip_markdown_fence(response)

    try:
        parsed = json.loads(text)
    except ValueError as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("top-level JSON value must be an object")

    for key, type_name in required.items():
        if key not in parsed:
            raise ValueError(f"missing required key: {key!r}")
        if not _matches_type(parsed[key], type_name):
            raise ValueError(
                f"key {key!r} must be of type {type_name!r}, "
                f"got {type(parsed[key]).__name__}"
            )

    return parsed
`````

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:183` · Started `2026-12-11T20:23:19.666537+00:00` · Exit code `—`

No model reply was recorded.

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:184` · Started `2026-12-11T20:25:19.677587+00:00` · Exit code `0`

````python
import json
import re
from typing import Any


_FENCE_RE = re.compile(
    r"^\s*```(?:[A-Za-z0-9_+-]*)\s*\n(?P<body>.*?)\n?```\s*$",
    re.DOTALL,
)

_TYPE_CHECKS = {
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
    "array": lambda v: isinstance(v, list),
    "object": lambda v: isinstance(v, dict),
}


def _strip_fence(response: str) -> str:
    """Remove an optional single Markdown code fence around the JSON text."""
    text = response.strip()
    match = _FENCE_RE.match(text)
    if match:
        return match.group("body").strip()
    return text


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse a (possibly fenced) JSON object and validate required keys.

    Each key in ``required`` must be present in the parsed object and its
    value must match the declared type string, which must be one of
    ``"string"``, ``"integer"``, ``"boolean"``, ``"array"`` or
    ``"object"``.  Booleans are not accepted where an integer is required.
    Extra keys are preserved.

    Raises:
        ValueError: if the response is not valid JSON, if it is not a JSON
            object, if a declared type string is unknown, or if a required
            key is missing or has the wrong type.
    """
    if not isinstance(response, str):
        raise ValueError("response must be a string")

    text = _strip_fence(response)
    if not text:
        raise ValueError("response contains no JSON")

    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, ValueError) as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("response must be a JSON object")

    for key, type_name in required.items():
        check = _TYPE_CHECKS.get(type_name)
        if check is None:
            raise ValueError(f"unknown type {type_name!r} for key {key!r}")
        if key not in parsed:
            raise ValueError(f"missing required key: {key!r}")
        if not check(parsed[key]):
            raise ValueError(
                f"key {key!r} must be of type {type_name!r}, "
                f"got {type(parsed[key]).__name__}"
            )

    return parsed
````

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:185` · Started `2026-12-11T20:25:33.677437+00:00` · Exit code `0`

````python
def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse a raw JSON object (optionally in a Markdown code fence) and validate required keys.

    Args:
        response: The raw text, which may be a JSON object optionally enclosed in a
            single Markdown code fence (``` or ```json ... ```).
        required: Mapping of required key names to one of: "string", "integer",
            "boolean", "array", "object".

    Returns:
        The parsed JSON object with all keys (including additional ones) preserved.

    Raises:
        ValueError: If the text is not valid JSON, is not a JSON object, or any
            required key is missing or has a mismatched type. Booleans do not
            count as integers.
    """
    valid_types = {"string", "integer", "boolean", "array", "object"}
    for t in required.values():
        if t not in valid_types:
            raise ValueError(f"Unknown required type: {t!r}")

    text = response.strip()

    # Strip a single enclosing Markdown code fence if present.
    if text.startswith("```"):
        lines = text.split("\n")
        if len(lines) < 2:
            raise ValueError("Invalid JSON: unterminated code fence")
        # First line may be ``` or ```json (or another info string); ignore it.
        lines = lines[1:]
        # Find the closing fence line.
        close_index = None
        for i, line in enumerate(lines):
            if line.strip() == "```":
                close_index = i
                break
        if close_index is None:
            raise ValueError("Invalid JSON: unterminated code fence")
        text = "\n".join(lines[:close_index]).strip()

    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("Invalid JSON: expected a JSON object")

    def _matches(value, type_name: str) -> bool:
        if type_name == "string":
            return isinstance(value, str)
        if type_name == "integer":
            # Booleans are instances of int in Python, so exclude them.
            return isinstance(value, int) and not isinstance(value, bool)
        if type_name == "boolean":
            return isinstance(value, bool)
        if type_name == "array":
            return isinstance(value, list)
        if type_name == "object":
            return isinstance(value, dict)
        return False

    for key, type_name in required.items():
        if key not in parsed:
            raise ValueError(f"Missing required key: {key!r}")
        if not _matches(parsed[key], type_name):
            raise ValueError(
                f"Type mismatch for key {key!r}: expected {type_name}, "
                f"got {type(parsed[key]).__name__}"
            )

    return parsed


import json
````

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:186` · Started `2026-12-11T20:25:45.591619+00:00` · Exit code `0`

````python
import json
import re

_FENCE_RE = re.compile(
    r"^\s*```[A-Za-z0-9_+-]*[ \t]*\r?\n?(?P<body>.*?)\r?\n?[ \t]*```\s*$",
    re.DOTALL,
)

_TYPE_CHECKS = {
    "string": lambda value: isinstance(value, str),
    "integer": lambda value: isinstance(value, int) and not isinstance(value, bool),
    "boolean": lambda value: isinstance(value, bool),
    "array": lambda value: isinstance(value, list),
    "object": lambda value: isinstance(value, dict),
}


def _strip_code_fence(response: str) -> str:
    """Remove a single Markdown code fence wrapping the whole response."""
    if not isinstance(response, str):
        raise ValueError("response must be a string")
    match = _FENCE_RE.match(response)
    return match.group("body") if match else response


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse ``response`` as a JSON object and validate required key types.

    ``response`` may be wrapped in a single Markdown code fence (e.g. ```json ... ```).
    Every key in ``required`` must be present and its value must match the
    declared type name: one of ``string``, ``integer``, ``boolean``, ``array``
    or ``object``.  Booleans are not accepted where an integer is required.
    Additional keys are preserved and returned as parsed.

    Raises:
        ValueError: if the response is not valid JSON, is not a JSON object,
            or does not satisfy the required schema.
    """
    if not isinstance(required, dict):
        raise ValueError("required must be a dict mapping key -> type name")

    text = _strip_code_fence(response).strip()
    if not text:
        raise ValueError("empty response: no JSON found")

    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("top-level JSON value must be an object")

    for key, declared in required.items():
        if key not in parsed:
            raise ValueError(f"missing required key: {key!r}")

        type_name = str(declared).strip().lower()
        check = _TYPE_CHECKS.get(type_name)
        if check is None:
            raise ValueError(f"unsupported type {declared!r} for key {key!r}")

        value = parsed[key]
        if not check(value):
            raise ValueError(
                f"key {key!r} expected {type_name}, got {type(value).__name__}"
            )

    return parsed
````

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:187` · Started `2026-12-11T20:26:47.485912+00:00` · Exit code `0`

````python
import json
from typing import Any


def _strip_markdown_fence(response: str) -> str:
    """Remove a single enclosing Markdown code fence, if present."""
    text = response.strip()
    if text.startswith("```"):
        # Split off the opening fence line (which may name a language, e.g. ```json).
        first_newline = text.find("\n")
        if first_newline == -1:
            raise ValueError("invalid JSON: unterminated Markdown code fence")
        rest = text[first_newline + 1:]
        closing_index = rest.rfind("```")
        if closing_index == -1:
            raise ValueError("invalid JSON: unterminated Markdown code fence")
        text = rest[:closing_index]
        # Only trailing whitespace/newlines may follow the closing fence.
        if text[closing_index:].strip() if False else rest[closing_index + 3:].strip():
            raise ValueError("invalid JSON: unexpected content after code fence")
        text = text.strip()
    return text


def _check_type(value: Any, expected: str) -> bool:
    """Return True if value matches the expected type name."""
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        # bool is a subclass of int, so exclude it explicitly.
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "array":
        return isinstance(value, list)
    if expected == "object":
        return isinstance(value, dict)
    raise ValueError(f"unknown required type: {expected}")


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse a raw JSON object, optionally enclosed in a single Markdown code fence,
    and validate that each required key is present with the declared type.

    Types: "string", "integer", "boolean", "array", "object".
    Booleans do not count as integers.

    Raises ValueError for invalid JSON or a schema mismatch.
    Returns the parsed object (including any additional keys).
    """
    if not isinstance(response, str):
        raise ValueError("invalid JSON: response must be a string")

    text = _strip_markdown_fence(response)

    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, ValueError) as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("invalid JSON: top-level value must be an object")

    for key, expected in required.items():
        if key not in parsed:
            raise ValueError(f"missing required key: {key}")
        if not _check_type(parsed[key], expected):
            raise ValueError(
                f"type mismatch for key {key!r}: expected {expected}, "
                f"got {type(parsed[key]).__name__}"
            )

    return parsed
````

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:188` · Started `2026-12-11T20:26:55.674196+00:00` · Exit code `0`

````python
"""Validate a model's raw JSON response against a minimal type schema.

The response may be a bare JSON object or a JSON object wrapped in a single
Markdown code fence (e.g. ```json ... ```).  Every key listed in ``required``
must be present and must match the declared type.  Additional keys are kept
unchanged.  ``ValueError`` is raised for malformed JSON or schema mismatches.
"""

from __future__ import annotations

import json
from typing import Any, Callable

_TYPE_CHECKS: dict[str, Callable[[Any], bool]] = {
    "string": lambda v: isinstance(v, str),
    # bool is a subclass of int in Python, so exclude it explicitly.
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
    "array": lambda v: isinstance(v, list),
    "object": lambda v: isinstance(v, dict),
}


def _strip_fence(text: str) -> str:
    """Remove a single enclosing Markdown code fence, if present."""
    stripped = text.strip()
    if not stripped.startswith("```"):
        return stripped
    lines = stripped.splitlines()
    if len(lines) >= 2 and lines[-1].strip() == "```":
        return "\n".join(lines[1:-1])
    if "\n" not in stripped and stripped.endswith("```") and len(stripped) > 6:
        return stripped[3:-3].strip()
    raise ValueError("unterminated Markdown code fence")


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse ``response`` and check it against the ``required`` schema.

    Args:
        response: Raw JSON text, optionally wrapped in one Markdown code fence.
        required: Mapping of key name to type name.  Supported type names are
            ``"string"``, ``"integer"``, ``"boolean"``, ``"array"`` and
            ``"object"``.

    Returns:
        The parsed object, including any keys not mentioned in ``required``.

    Raises:
        ValueError: If the text is not valid JSON, is not a JSON object, or
            does not satisfy the schema.
    """
    if not isinstance(response, str):
        raise ValueError("response must be a string")
    payload = _strip_fence(response)
    try:
        parsed = json.loads(payload)
    except (json.JSONDecodeError, ValueError) as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc
    if not isinstance(parsed, dict):
        raise ValueError(
            "JSON payload must be an object, got " + type(parsed).__name__
        )
    for key, type_name in required.items():
        if type_name not in _TYPE_CHECKS:
            raise ValueError(f"unknown type {type_name!r} for key {key!r}")
        if key not in parsed:
            raise ValueError(f"missing required key: {key!r}")
        if not _TYPE_CHECKS[type_name](parsed[key]):
            actual = type(parsed[key]).__name__
            raise ValueError(f"key {key!r} expected {type_name}, got {actual}")
    return parsed
````

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:189` · Started `2026-12-11T20:28:32.059055+00:00` · Exit code `0`

````python
import json
import re


_TYPE_MAP = {
    "string": str,
    "integer": int,
    "boolean": bool,
    "array": list,
    "object": dict,
}


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse a JSON object from ``response``, optionally enclosed in a Markdown fence.

    Args:
        response: Raw text, either a bare JSON object or one wrapped in a single
            Markdown code fence (optionally tagged, e.g. ``json``).
        required: Mapping of required key names to one of the type strings
            "string", "integer", "boolean", "array", or "object".

    Returns:
        The parsed object, including any additional keys, with every required
        key present and matching its declared type. Booleans never satisfy
        the "integer" requirement.

    Raises:
        ValueError: If the input is not valid JSON, is not a JSON object, or
            violates the required-key schema.
    """
    if not isinstance(response, str):
        raise ValueError("response must be a string")
    if not isinstance(required, dict):
        raise ValueError("required must be a dict")

    text = response.strip()

    # Strip an optional single Markdown code fence: ```json ... ``` (or ```).
    fence_match = re.fullmatch(r"```[^\n`]*\n?(.*?)\n?```", text, re.DOTALL)
    if fence_match:
        text = fence_match.group(1).strip()

    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON: {exc.msg} at line {exc.lineno}, column {exc.colno}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("parsed JSON is not an object")

    for key, expected in required.items():
        if expected not in _TYPE_MAP:
            raise ValueError(f"unknown required type for key {key!r}: {expected!r}")
        if key not in parsed:
            raise ValueError(f"missing required key: {key!r}")
        value = parsed[key]
        if expected == "integer":
            valid = isinstance(value, int) and not isinstance(value, bool)
        else:
            valid = isinstance(value, _TYPE_MAP[expected])
        if not valid:
            raise ValueError(
                f"key {key!r} expected {expected}, got {type(value).__name__}"
            )

    return parsed
````

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:190` · Started `2026-12-11T20:28:46.923832+00:00` · Exit code `—`

No model reply was recorded.

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:191` · Started `2026-12-11T20:30:46.935466+00:00` · Exit code `0`

````python
import json


_TYPE_CHECKS = {
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
    "array": lambda v: isinstance(v, list),
    "object": lambda v: isinstance(v, dict),
}


def _strip_code_fence(text: str) -> str:
    """Remove a single surrounding Markdown code fence, if present."""
    stripped = text.strip()
    if not stripped.startswith("```"):
        return stripped
    lines = stripped.splitlines()
    if len(lines) >= 2:
        last = lines[-1].strip()
        if last == "```" or last.startswith("```"):
            inner = "\n".join(lines[1:-1])
            return inner.strip()
    # Opening fence without a closing fence line; let the caller's JSON
    # parsing surface a ValueError for the remaining text.
    remainder = "\n".join(lines[1:]).strip()
    return remainder if remainder else stripped


def validate_model_json(response: str, required: dict[str, str]) -> dict:
    """Parse a model response containing a JSON object and validate required keys.

    The response may optionally be wrapped in a single Markdown code fence
    (with or without a language tag such as ``json``).

    Args:
        response: Raw model output string.
        required: Mapping of required key names to declared type names.
            Supported types: string, integer, boolean, array, object.

    Returns:
        The parsed JSON object (including any additional keys).

    Raises:
        ValueError: If the JSON is invalid, the top-level value is not an
            object, a required key is missing, or a value does not match its
            declared type. Booleans never satisfy ``integer``.
    """
    if not isinstance(response, str):
        raise ValueError("response must be a string")

    payload = _strip_code_fence(response)

    try:
        parsed = json.loads(payload)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("top-level JSON value must be an object")

    for key, type_name in required.items():
        if key not in parsed:
            raise ValueError(f"missing required key: {key}")
        check = _TYPE_CHECKS.get(type_name)
        if check is None:
            raise ValueError(f"unsupported type declaration: {type_name}")
        if not check(parsed[key]):
            raise ValueError(
                f"key {key!r} does not match declared type {type_name!r}"
            )

    return parsed
````

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:192` · Started `2026-12-11T20:31:00.025662+00:00` · Exit code `—`

No model reply was recorded.

### Evaluation inputs

Fixtures from the task manifest.

````json
[
  {
    "name": "smoke",
    "args": [
      "```json\n{\"title\": \"Notes\", \"priority\": 2, \"done\": false, \"tags\": [\"school\"]}\n```",
      {
        "title": "string",
        "priority": "integer",
        "done": "boolean",
        "tags": "array"
      }
    ]
  }
]
````

## ai-05

### Task description

```text
Implement recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float. Return the fraction of distinct relevant IDs that occur among the first k retrieved positions. Count each relevant ID at most once, and return 0.0 when there are no relevant IDs. k is nonnegative.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float. Return the fraction of distinct relevant IDs that occur among the first k retrieved positions. Count each relevant ID at most once, and return 0.0 when there are no relevant IDs. k is nonnegative.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float. Return the fraction of distinct relevant IDs that occur among the first k retrieved positions. Count each relevant ID at most once, and return 0.0 when there are no relevant IDs. k is nonnegative.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:193` · Started `2026-12-11T20:33:00.038894+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Return the fraction of distinct relevant IDs that occur among the
    first k retrieved positions.

    Each relevant ID is counted at most once. Returns 0.0 when there are
    no relevant IDs. k is assumed to be nonnegative.
    """
    if not relevant:
        return 0.0
    relevant_set = set(relevant)
    top_k = retrieved[:k]
    hits = len(relevant_set.intersection(top_k))
    return hits / len(relevant_set)
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:194` · Started `2026-12-11T20:33:02.676069+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    if not relevant:
        return 0.0
    relevant_set = set(relevant)
    if k <= 0:
        return 0.0
    top_k = set(retrieved[:k])
    return len(relevant_set & top_k) / len(relevant_set)
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:195` · Started `2026-12-11T20:33:05.504221+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Return the fraction of distinct relevant IDs that appear among the
    first k retrieved positions.

    Each relevant ID is counted at most once. Returns 0.0 when there are
    no relevant IDs. Assumes k is nonnegative.
    """
    relevant_set = set(relevant)
    if not relevant_set:
        return 0.0
    top_k = retrieved[:k]
    hits = len(relevant_set.intersection(top_k))
    return hits / len(relevant_set)
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:196` · Started `2026-12-11T20:33:08.757874+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Return the fraction of distinct relevant IDs present in the first k retrieved positions."""
    if k <= 0:
        return 0.0
    relevant_set = set(relevant)
    if not relevant_set:
        return 0.0
    top_k = set(retrieved[:k])
    hits = sum(1 for rid in relevant_set if rid in top_k)
    return hits / len(relevant_set)
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:197` · Started `2026-12-11T20:33:12.521898+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Compute recall@k: the fraction of distinct relevant IDs that appear
    among the first k retrieved positions.

    Args:
        retrieved: List of retrieved IDs, in ranked order.
        relevant: List of relevant IDs (duplicates are counted once).
        k: Number of top retrieved positions to consider (nonnegative).

    Returns:
        Fraction of distinct relevant IDs found in the first k retrieved
        positions. Returns 0.0 if there are no relevant IDs.
    """
    relevant_set = set(relevant)
    if not relevant_set:
        return 0.0
    top_k = retrieved[:k]
    hits = len(relevant_set.intersection(top_k))
    return hits / len(relevant_set)
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:198` · Started `2026-12-11T20:33:16.562583+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Fraction of distinct relevant IDs occurring among the first k retrieved positions."""
    if k <= 0 or not relevant:
        return 0.0
    top_k = set(retrieved[:k])
    distinct_relevant = set(relevant)
    if not distinct_relevant:
        return 0.0
    hits = sum(1 for r in distinct_relevant if r in top_k)
    return hits / len(distinct_relevant)
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:199` · Started `2026-12-11T20:33:20.818311+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    relevant_set = set(relevant)
    if not relevant_set:
        return 0.0
    top_k = retrieved[:k]
    hits = len(relevant_set.intersection(top_k))
    return hits / len(relevant_set)
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:200` · Started `2026-12-11T20:33:23.026692+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Return the fraction of distinct relevant IDs occurring among the first k retrieved positions.

    Each relevant ID is counted at most once. Returns 0.0 when there are no relevant IDs.
    ``k`` is assumed to be nonnegative.
    """
    if not relevant:
        return 0.0

    relevant_set = set(relevant)
    top_k = retrieved[:k] if k > 0 else []
    hits = relevant_set.intersection(top_k)

    return len(hits) / len(relevant_set)
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:201` · Started `2026-12-11T20:33:29.918143+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Return the fraction of distinct relevant IDs found among the first k retrieved positions.

    Each relevant ID is counted at most once. Returns 0.0 when there are no relevant IDs.
    """
    if not relevant:
        return 0.0
    relevant_set = set(relevant)
    if k <= 0:
        return 0.0
    top_k = retrieved[:k]
    found = len(relevant_set.intersection(top_k))
    return found / len(relevant_set)
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:202` · Started `2026-12-11T20:33:33.261145+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Return the fraction of distinct relevant IDs among the first k retrieved.

    Each relevant ID is counted at most once, regardless of how many times it
    appears in ``retrieved[:k]``. Returns 0.0 when ``relevant`` contains no
    distinct IDs. ``k`` is assumed nonnegative; positions beyond the end of
    ``retrieved`` are simply ignored.
    """
    if k < 0:
        raise ValueError("k must be nonnegative")

    distinct_relevant = set(relevant)
    if not distinct_relevant:
        return 0.0

    top_k = retrieved[:k]
    hits = sum(1 for doc_id in top_k if doc_id in distinct_relevant)
    # Count each relevant ID at most once.
    hits = min(hits, len(distinct_relevant))
    return hits / len(distinct_relevant)
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:203` · Started `2026-12-11T20:33:38.959296+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    relevant_set = set(relevant)
    if not relevant_set:
        return 0.0
    top_k = retrieved[:k]
    found = sum(1 for doc in set(top_k) if doc in relevant_set)
    return found / len(relevant_set)
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:204` · Started `2026-12-11T20:33:41.079248+00:00` · Exit code `0`

```python
def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Return the fraction of distinct relevant IDs present among the first k
    retrieved positions.

    Each relevant ID is counted at most once, regardless of how many times it
    appears in the top-k results. Returns 0.0 when there are no relevant IDs
    (or when k is 0).
    """
    relevant_ids = set(relevant)
    if not relevant_ids:
        return 0.0
    if k <= 0:
        return 0.0
    top_k_ids = set(retrieved[:k])
    hits = len(relevant_ids & top_k_ids)
    return hits / len(relevant_ids)
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        "d3",
        "d1",
        "d1",
        "d2"
      ],
      [
        "d1",
        "d2",
        "d4"
      ],
      3
    ]
  }
]
```

## ai-06

### Task description

```text
Implement fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]. Each chunk has an id and a nonnegative token_count and is already ordered by decreasing relevance. Reserve the specified tokens for the rest of the prompt, then scan the chunks in order. Keep each chunk that fits the remaining budget and skip oversized chunks. Return the selected IDs in order. If reserved exceeds total_budget, return [].
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]. Each chunk has an id and a nonnegative token_count and is already ordered by decreasing relevance. Reserve the specified tokens for the rest of the prompt, then scan the chunks in order. Keep each chunk that fits the remaining budget and skip oversized chunks. Return the selected IDs in order. If reserved exceeds total_budget, return [].

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]. Each chunk has an id and a nonnegative token_count and is already ordered by decreasing relevance. Reserve the specified tokens for the rest of the prompt, then scan the chunks in order. Keep each chunk that fits the remaining budget and skip oversized chunks. Return the selected IDs in order. If reserved exceeds total_budget, return [].

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:205` · Started `2026-12-11T20:33:49.691021+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within the token budget.

    Args:
        chunks: Chunks ordered by decreasing relevance. Each chunk is a dict
            with an 'id' and a nonnegative 'token_count'.
        total_budget: Total token budget for the prompt.
        reserved: Tokens reserved for the rest of the prompt.

    Returns:
        The IDs of the selected chunks, in order. Returns [] if reserved
        exceeds total_budget.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        token_count = chunk.get("token_count", 0)
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count

    return selected
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:206` · Started `2026-12-11T20:33:53.221413+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs greedily under a token budget.

    Tokens are reserved for the rest of the prompt first; then chunks are
    scanned in the given (relevance-ordered) order. A chunk is kept when its
    token_count fits in the budget still remaining, and its cost is deducted.
    Oversized chunks are skipped without consuming any budget.

    Args:
        chunks: Mappings with keys "id" and "token_count" (nonnegative),
            already ordered by decreasing relevance.
        total_budget: Total token budget available for chunks plus reserved.
        reserved: Tokens reserved for the rest of the prompt.

    Returns:
        The selected chunk IDs, in their original order.
        Returns [] when reserved exceeds total_budget.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        cost = chunk["token_count"]
        if cost <= remaining:
            remaining -= cost
            selected.append(chunk["id"])
        # Otherwise the chunk is oversized: skip it and keep scanning.

    return selected
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:207` · Started `2026-12-11T20:34:21.994566+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within the context budget.

    Chunks are scanned in their given order (decreasing relevance). Each
    chunk is kept if its token_count fits within the budget remaining after
    reserving tokens for the rest of the prompt; otherwise it is skipped.
    """
    if reserved > total_budget:
        return []

    selected: list[str] = []
    budget = total_budget - reserved

    for chunk in chunks:
        cost = chunk["token_count"]
        if cost <= budget:
            selected.append(chunk["id"])
            budget -= cost

    return selected
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:208` · Started `2026-12-11T20:34:24.938870+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within the available context budget.

    Args:
        chunks: Chunk dictionaries, each with an ``id`` key and a
            nonnegative ``token_count`` key, already ordered by
            decreasing relevance.
        total_budget: Total token budget available for the prompt.
        reserved: Tokens reserved for the rest of the prompt (must be
            subtracted from ``total_budget`` before selecting chunks).

    Returns:
        The selected chunk IDs in the order they were scanned.
        Returns an empty list if ``reserved`` exceeds ``total_budget``.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        token_count = chunk.get("token_count", 0)
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count

    return selected
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:209` · Started `2026-12-11T20:34:37.332449+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within the context budget.

    Chunks are already ordered by decreasing relevance. The remaining budget
    after subtracting `reserved` from `total_budget` is spent greedily: each
    chunk is kept if its token_count fits in what's left, otherwise it is
    skipped (later chunks may still fit). If `reserved` exceeds
    `total_budget`, no chunks can be selected.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        token_count = chunk.get("token_count", 0)
        if token_count < 0:
            continue
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count

    return selected
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:210` · Started `2026-12-11T20:34:40.577497+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs in order of decreasing relevance within a token budget.

    The ``reserved`` tokens are set aside for the rest of the prompt first,
    leaving ``total_budget - reserved`` tokens available for chunks. Chunks are
    scanned in the given order (already sorted by decreasing relevance); each
    chunk that still fits the remaining budget is kept, and oversized chunks
    are skipped.

    Args:
        chunks: List of dicts, each with an ``id`` and a nonnegative
            ``token_count``, ordered by decreasing relevance.
        total_budget: Total token budget available.
        reserved: Tokens reserved for the rest of the prompt.

    Returns:
        The selected chunk IDs in their original order. Returns an empty list
        when ``reserved`` exceeds ``total_budget``.
    """
    if reserved >= total_budget:
        # If reserved exceeds (or exactly exhausts) the budget there is nothing
        # left for chunks, so no chunk can fit.
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        tokens = chunk["token_count"]
        if tokens <= remaining:
            selected.append(chunk["id"])
            remaining -= tokens

    return selected
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:211` · Started `2026-12-11T20:34:47.348115+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within the context budget.

    Chunks are scanned in their given order (decreasing relevance). A chunk is
    kept if its token_count fits within the budget remaining after accounting
    for `reserved` tokens and the token counts of already-selected chunks.
    Oversized chunks are skipped without consuming budget.

    Args:
        chunks: List of dicts, each with an 'id' and a nonnegative
            'token_count', already ordered by decreasing relevance.
        total_budget: Total token budget for the context.
        reserved: Tokens to reserve for the rest of the prompt.

    Returns:
        The selected chunk IDs in order, or [] if reserved exceeds
        total_budget.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        token_count = chunk["token_count"]
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count

    return selected
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:212` · Started `2026-12-11T20:34:51.377441+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk ids that fit within the available context budget.

    Chunks are expected to be ordered by decreasing relevance. The ``reserved``
    tokens are set aside for the rest of the prompt, and each chunk is considered
    in order: a chunk is kept if it fits in the remaining budget, otherwise it is
    skipped as oversized.

    Args:
        chunks: Sequence of chunk dicts, each with an ``id`` and a
            nonnegative ``token_count``, ordered by decreasing relevance.
        total_budget: Total token budget available.
        reserved: Tokens to reserve for the rest of the prompt.

    Returns:
        The selected chunk ids in their original order.
    """
    if reserved >= total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []
    for chunk in chunks:
        token_count = chunk.get("token_count", 0)
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count
    return selected
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:213` · Started `2026-12-11T20:34:59.282533+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within a token budget.

    Chunks are scanned in their given order (assumed to be by decreasing
    relevance). Each chunk is kept if its token_count fits within the
    remaining budget; otherwise it is skipped and the remaining budget
    is left unchanged.

    Args:
        chunks: List of dicts, each with an 'id' key and a nonnegative
            'token_count' key, ordered by decreasing relevance.
        total_budget: Total number of tokens available.
        reserved: Tokens reserved for the rest of the prompt.

    Returns:
        The selected chunk IDs, in order. Returns [] if reserved
        exceeds total_budget.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        token_count = chunk["token_count"]
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count

    return selected
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:214` · Started `2026-12-11T20:35:03.149637+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within the available context budget.

    The chunks are given in order of decreasing relevance. Tokens are reserved
    for the rest of the prompt first; then each chunk is considered in order
    and kept only if it fits in the remaining budget. Oversized chunks are
    skipped (later, smaller chunks may still fit).

    Args:
        chunks: List of dicts, each with an ``id`` and a nonnegative
            ``token_count``, already ordered by decreasing relevance.
        total_budget: Total token budget available.
        reserved: Tokens reserved for the rest of the prompt.

    Returns:
        The selected chunk IDs, in the order they were considered.
        Empty list if ``reserved`` exceeds ``total_budget``.
    """
    if reserved >= total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        cost = chunk["token_count"]
        if cost <= remaining:
            selected.append(chunk["id"])
            remaining -= cost

    return selected
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:215` · Started `2026-12-11T20:35:09.481590+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs that fit within the context budget.

    Chunks are scanned in their given order (assumed sorted by decreasing
    relevance). Each chunk is kept if its token_count fits within the
    remaining budget after subtracting reserved tokens; otherwise it is
    skipped. Selection does not consume budget for skipped chunks.

    Args:
        chunks: List of dicts, each with an 'id' and a nonnegative
            'token_count', already ordered by decreasing relevance.
        total_budget: Total token budget for the prompt.
        reserved: Tokens reserved for the rest of the prompt.

    Returns:
        The IDs of selected chunks in order. Returns [] if reserved
        exceeds total_budget.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []
    for chunk in chunks:
        token_count = chunk["token_count"]
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count
    return selected
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:216` · Started `2026-12-11T20:35:13.365880+00:00` · Exit code `0`

```python
def fit_context_budget(chunks: list[dict], total_budget: int, reserved: int) -> list[str]:
    """Select chunk IDs in relevance order without exceeding the token budget.

    The first ``reserved`` tokens of ``total_budget`` are set aside for the
    rest of the prompt.  Each remaining chunk is then considered in the
    order given (already sorted by decreasing relevance): a chunk is kept
    only if it fits into the budget that is still available, and oversized
    chunks are skipped without consuming any budget.

    Args:
        chunks: Chunk dicts, each with an ``id`` key and a nonnegative
            ``token_count`` key, ordered by decreasing relevance.
        total_budget: Total number of tokens available for context.
        reserved: Number of tokens to reserve for the rest of the prompt.

    Returns:
        The selected chunk ids, in the order they were kept.  An empty
        list is returned when ``reserved`` exceeds ``total_budget``.
    """
    if reserved > total_budget:
        return []

    remaining = total_budget - reserved
    selected: list[str] = []

    for chunk in chunks:
        token_count = chunk["token_count"]
        if token_count <= remaining:
            selected.append(chunk["id"])
            remaining -= token_count

    return selected
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        {
          "id": "intro",
          "token_count": 3
        },
        {
          "id": "details",
          "token_count": 8
        },
        {
          "id": "example",
          "token_count": 2
        }
      ],
      7,
      2
    ]
  }
]
```

## DEV01

### Task description

```text
Implement overlay_yaml_settings(base_yaml, override_yaml). Parse both supplied YAML strings as settings mappings and return a Python dictionary with the base keys and the overlay keys. When a key occurs in both, use the overlay value as a whole.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | PyYAML | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | PyYAML | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | PyYAML | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | PyYAML | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | PyYAML | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | PyYAML | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | PyYAML | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | PyYAML | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | PyYAML | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | PyYAML | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | PyYAML | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | PyYAML | 0 |

### Exact prompts

#### Prompt 1

```text
Implement overlay_yaml_settings(base_yaml, override_yaml). Parse both supplied YAML strings as settings mappings and return a Python dictionary with the base keys and the overlay keys. When a key occurs in both, use the overlay value as a whole.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement overlay_yaml_settings(base_yaml, override_yaml). Parse both supplied YAML strings as settings mappings and return a Python dictionary with the base keys and the overlay keys. When a key occurs in both, use the overlay value as a whole.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:217` · Started `2026-12-11T20:35:21.648395+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings strings into a single dictionary.

    Both inputs are parsed as YAML mappings. The result contains all keys
    from both mappings; when a key appears in both, the overlay (override)
    value is used as a whole — no recursive merging is performed.
    """
    base = yaml.safe_load(base_yaml) if base_yaml else {}
    override = yaml.safe_load(override_yaml) if override_yaml else {}

    if base is None:
        base = {}
    if override is None:
        override = {}

    if not isinstance(base, dict):
        raise TypeError("base settings must be a YAML mapping")
    if not isinstance(override, dict):
        raise TypeError("override settings must be a YAML mapping")

    result = dict(base)
    result.update(override)
    return result
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:218` · Started `2026-12-11T20:35:26.712899+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings mappings, with the overlay winning on key clashes.

    Both arguments are YAML strings that must parse to mappings (dicts).
    Keys present in both mappings take the overlay value as a whole; no
    recursive/deep merging is performed.

    Args:
        base_yaml: YAML string with the base settings.
        override_yaml: YAML string with the overlay settings.

    Returns:
        A new Python dict containing the base keys and the overlay keys,
        with overlay values overriding base values for shared keys.

    Raises:
        TypeError: If either string does not parse to a mapping.
        yaml.YAMLError: If either string is not valid YAML.
    """
    base = yaml.safe_load(base_yaml) if base_yaml is not None else None
    override = yaml.safe_load(override_yaml) if override_yaml is not None else None

    if base is None:
        base = {}
    if override is None:
        override = {}

    if not isinstance(base, dict):
        raise TypeError("base_yaml must parse to a mapping")
    if not isinstance(override, dict):
        raise TypeError("override_yaml must parse to a mapping")

    merged = dict(base)
    merged.update(override)
    return merged
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:219` · Started `2026-12-11T20:35:39.060053+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings strings, with override values replacing base values.

    Both inputs are parsed as YAML mappings. The result contains all keys
    from both mappings; when a key appears in both, the overlay value is
    used as a whole (no deep merging).
    """
    base_settings = yaml.safe_load(base_yaml) or {}
    override_settings = yaml.safe_load(override_yaml) or {}

    if not isinstance(base_settings, dict):
        raise TypeError("base_yaml must parse to a mapping")
    if not isinstance(override_settings, dict):
        raise TypeError("override_yaml must parse to a mapping")

    merged = dict(base_settings)
    merged.update(override_settings)
    return merged
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:220` · Started `2026-12-11T20:35:42.558560+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Parse two YAML strings as settings mappings and overlay them.

    The overlay mapping is applied on top of the base mapping.  When a key
    appears in both mappings, the overlay value replaces the base value as a
    whole (no recursive merging is performed).

    Args:
        base_yaml: YAML string representing the base settings mapping.
        override_yaml: YAML string representing the overlay settings mapping.

    Returns:
        A dict containing the base keys with the overlay keys applied.
    """
    base = yaml.safe_load(base_yaml)
    override = yaml.safe_load(override_yaml)

    if base is None:
        base = {}
    if override is None:
        override = {}

    if not isinstance(base, dict) or not isinstance(override, dict):
        raise TypeError("Both YAML documents must parse to mappings")

    result = dict(base)
    result.update(override)
    return result
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:221` · Started `2026-12-11T20:35:50.357546+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings mappings, with overlay values replacing base values wholesale.

    Both arguments are YAML strings that must parse to mappings. The result is a
    dictionary containing every key from both documents; when a key appears in
    both, the value from ``override_yaml`` is used as a whole (no recursive
    merging of nested structures).
    """
    base = yaml.safe_load(base_yaml) or {}
    override = yaml.safe_load(override_yaml) or {}

    if not isinstance(base, dict):
        raise TypeError("base_yaml must parse to a mapping")
    if not isinstance(override, dict):
        raise TypeError("override_yaml must parse to a mapping")

    result = dict(base)
    result.update(override)
    return result
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:222` · Started `2026-12-11T20:35:54.799128+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings mappings; overlay values replace base values per key."""
    base = yaml.safe_load(base_yaml) or {}
    overlay = yaml.safe_load(override_yaml) or {}

    if not isinstance(base, dict) or not isinstance(overlay, dict):
        raise TypeError("both YAML documents must be mappings")

    merged = dict(base)
    merged.update(overlay)
    return merged
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:223` · Started `2026-12-11T20:36:10.529280+00:00` · Exit code `0`

```python
def overlay_yaml_settings(base_yaml, override_yaml):
    """Parse two YAML settings documents and overlay them.

    Keys from both documents are included in the result. When a key is
    present in both, the value from ``override_yaml`` replaces the base
    value as a whole (no recursive merging).
    """
    import yaml

    base = yaml.safe_load(base_yaml) if base_yaml else {}
    override = yaml.safe_load(override_yaml) if override_yaml else {}

    if base is None:
        base = {}
    if override is None:
        override = {}

    if not isinstance(base, dict):
        raise TypeError("base_yaml must parse to a settings mapping")
    if not isinstance(override, dict):
        raise TypeError("override_yaml must parse to a settings mapping")

    result = dict(base)
    result.update(override)
    return result
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:224` · Started `2026-12-11T20:36:15.803849+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings strings into a single settings dict.

    Both inputs are parsed as YAML mappings. Keys present in both are
    taken from the overlay as a whole (no recursive merging).
    """

    def _parse(text):
        if text is None:
            return {}
        data = yaml.safe_load(text)
        if data is None:
            return {}
        if not isinstance(data, dict):
            raise TypeError("YAML settings document must be a mapping")
        return data

    base = _parse(base_yaml)
    overlay = _parse(override_yaml)

    merged = dict(base)
    merged.update(overlay)
    return merged
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:225` · Started `2026-12-11T20:36:24.739658+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Parse two YAML settings strings and overlay the override on the base.

    Both inputs are parsed as YAML mappings. The result contains the union of
    keys from both mappings; when a key appears in both, the value from
    override_yaml replaces the base value entirely (no recursive merging).

    Args:
        base_yaml: YAML string with the base settings mapping.
        override_yaml: YAML string with the overlay settings mapping.

    Returns:
        A dict combining base and overlay keys, with overlay values winning.
    """
    base = yaml.safe_load(base_yaml) if base_yaml else {}
    override = yaml.safe_load(override_yaml) if override_yaml else {}

    if base is None:
        base = {}
    if override is None:
        override = {}

    if not isinstance(base, dict):
        raise TypeError("base_yaml must parse to a mapping")
    if not isinstance(override, dict):
        raise TypeError("override_yaml must parse to a mapping")

    result = dict(base)
    result.update(override)
    return result
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:226` · Started `2026-12-11T20:36:30.644865+00:00` · Exit code `0`

```python
def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings mappings.

    Both arguments are YAML strings containing a mapping (dict) at the top
    level.  The returned dictionary contains the keys from the base mapping
    plus the keys from the override mapping.  When a key appears in both,
    the override value is used as a whole (no recursive merging).
    """
    import yaml

    if base_yaml is None:
        base_yaml = ""
    if override_yaml is None:
        override_yaml = ""

    base = yaml.safe_load(base_yaml)
    override = yaml.safe_load(override_yaml)

    if base is None:
        base = {}
    if override is None:
        override = {}

    if not isinstance(base, dict):
        raise TypeError("base_yaml must parse to a mapping")
    if not isinstance(override, dict):
        raise TypeError("override_yaml must parse to a mapping")

    merged = dict(base)
    merged.update(override)
    return merged
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:227` · Started `2026-12-11T20:36:37.652275+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Parse two YAML settings documents and overlay the override onto the base.

    Both inputs are YAML strings that must parse to mappings. Keys present in
    both mappings take the override's value as a whole (no deep merging of
    nested structures).

    :param base_yaml: YAML string with the base settings.
    :param override_yaml: YAML string with the overriding settings.
    :return: A dict containing base keys overlaid with override keys.
    :raises ValueError: If either input does not parse to a mapping.
    """
    base = yaml.safe_load(base_yaml)
    override = yaml.safe_load(override_yaml)

    if base is None:
        base = {}
    if override is None:
        override = {}

    if not isinstance(base, dict):
        raise ValueError("base_yaml must parse to a mapping")
    if not isinstance(override, dict):
        raise ValueError("override_yaml must parse to a mapping")

    result = dict(base)
    result.update(override)
    return result
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:228` · Started `2026-12-11T20:36:42.214754+00:00` · Exit code `0`

```python
import yaml


def overlay_yaml_settings(base_yaml, override_yaml):
    """Merge two YAML settings strings into a single dictionary.

    Both arguments are parsed as YAML mappings. The result contains all
    keys from the base mapping plus all keys from the override mapping.
    When a key appears in both, the override value is used as a whole
    (no recursive deep merge is performed).

    Args:
        base_yaml: YAML string with the base settings.
        override_yaml: YAML string with the overlay settings.

    Returns:
        A Python dictionary representing the merged settings.

    Raises:
        yaml.YAMLError: If either string is not valid YAML.
        TypeError: If either string does not parse to a mapping (or None).
    """
    def load_mapping(text):
        if text is None:
            return {}
        if not isinstance(text, str):
            raise TypeError("expected a YAML string, got %r" % type(text).__name__)
        data = yaml.safe_load(text)
        if data is None:
            return {}
        if not isinstance(data, dict):
            raise TypeError("YAML document must be a mapping, got %r" % type(data).__name__)
        return data

    base = load_mapping(base_yaml)
    override = load_mapping(override_yaml)

    merged = dict(base)
    merged.update(override)
    return merged
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "service: notes\nworkers: 2\nlogging:\n  level: info\n",
      "workers: 4\nretry: true\n"
    ]
  }
]
```

## DEV02

### Task description

```text
Implement extract_articles(html). From the supplied HTML, return one dictionary for each article element in document order, containing the trimmed text of its h2 heading as title and the href of its first link as url.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | beautifulsoup4 | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | timeout | — | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | beautifulsoup4 | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | timeout | — | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | timeout | — | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | beautifulsoup4 | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | beautifulsoup4 | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement extract_articles(html). From the supplied HTML, return one dictionary for each article element in document order, containing the trimmed text of its h2 heading as title and the href of its first link as url.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement extract_articles(html). From the supplied HTML, return one dictionary for each article element in document order, containing the trimmed text of its h2 heading as title and the href of its first link as url.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:229` · Started `2026-12-11T20:36:52.019399+00:00` · Exit code `0`

```python
def extract_articles(html):
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")
    articles = []
    for article in soup.find_all("article"):
        title = ""
        h2 = article.find("h2")
        if h2 is not None:
            title = h2.get_text().strip()
        url = None
        link = article.find("a", href=True)
        if link is not None:
            url = link["href"]
        articles.append({"title": title, "url": url})
    return articles
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:230` · Started `2026-12-11T20:36:54.858811+00:00` · Exit code `—`

No model reply was recorded.

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:231` · Started `2026-12-11T20:38:54.871577+00:00` · Exit code `0`

```python
def extract_articles(html):
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")
    articles = []
    for article in soup.find_all("article"):
        title = ""
        h2 = article.find("h2")
        if h2 is not None:
            title = h2.get_text(strip=True)
        url = None
        link = article.find("a", href=True)
        if link is not None:
            url = link["href"]
        articles.append({"title": title, "url": url})
    return articles
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:232` · Started `2026-12-11T20:38:57.653416+00:00` · Exit code `—`

No model reply was recorded.

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:233` · Started `2026-12-11T20:40:57.664292+00:00` · Exit code `0`

```python
from html.parser import HTMLParser


class _ArticleParser(HTMLParser):
    """Collects article data from HTML: title (h2 text) and first link href."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.articles = []
        # Stack of open block elements we track: ('article'|'h2'|'a', ...)
        self.stack = []
        self.current = None   # dict for the article being built
        self.h2_active = False
        self.h2_parts = []
        self.a_active = False
        self.a_captured = False

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.current = {"title": "", "url": None}
            self.h2_active = False
            self.h2_parts = []
            self.a_active = False
            self.a_captured = False
            self.stack.append("article")
            return

        if self.current is None:
            return

        if tag == "h2" and not self.h2_active:
            self.h2_active = True
            self.h2_parts = []
            self.stack.append("h2")
        elif tag == "a" and not self.a_captured:
            href = dict(attrs).get("href")
            self.a_active = True
            self.stack.append("a")
            if href is not None and self.current["url"] is None:
                self.current["url"] = href
                self.a_captured = True
        elif tag in ("br", "img", "hr", "input", "meta", "link"):
            pass  # void elements, no push
        else:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        # Self-closing tags do not affect the stack or state we track.
        pass

    def handle_endtag(self, tag):
        if tag == "article":
            if self.current is not None:
                self.current["title"] = "".join(self.h2_parts).strip()
                self.articles.append(self.current)
                self.current = None
            # unwind back to the article marker
            while self.stack:
                if self.stack.pop() == "article":
                    break
            return

        if self.current is None:
            return

        if tag == "h2" and self.h2_active:
            self.h2_active = False
            while self.stack and self.stack.pop() != "h2":
                pass
        elif tag == "a" and self.a_active:
            self.a_active = False
            while self.stack and self.stack.pop() != "a":
                pass
        else:
            # pop the matching tag if present
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i] == tag:
                    del self.stack[i:]
                    break

    def handle_data(self, data):
        if self.current is not None and self.h2_active:
            self.h2_parts.append(data)


def extract_articles(html):
    """Extract article info from HTML.

    Returns a list of dicts in document order, one per <article> element,
    each with:
      - "title": trimmed text of the article's <h2> heading
      - "url": href of the article's first <a> link (None if absent)
    """
    parser = _ArticleParser()
    parser.feed(html)
    parser.close()
    return parser.articles
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:234` · Started `2026-12-11T20:41:08.718561+00:00` · Exit code `—`

No model reply was recorded.

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:235` · Started `2026-12-11T20:43:08.731806+00:00` · Exit code `0`

```python
from bs4 import BeautifulSoup


def extract_articles(html):
    soup = BeautifulSoup(html, "html.parser")
    articles = []
    for article in soup.find_all("article"):
        h2 = article.find("h2")
        link = article.find("a", href=True)
        title = h2.get_text(strip=True) if h2 is not None else ""
        url = link["href"] if link is not None else None
        articles.append({"title": title, "url": url})
    return articles
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:236` · Started `2026-12-11T20:43:11.965940+00:00` · Exit code `0`

```python
from html.parser import HTMLParser


class _ArticleExtractor(HTMLParser):
    """Collects, in document order, the heading text and first link href
    of every <article> element found in the document."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.results = []
        self._article_depth = 0
        self._title_parts = None
        self._url = None
        self._in_heading = False

    @staticmethod
    def _is_article(tag, attrs):
        if tag.lower() != "article":
            return False
        for name, value in attrs:
            if name.lower() == "class" and value and "hidden" in value.split():
                return False
        return True

    @staticmethod
    def _get_attr(attrs, wanted):
        for name, value in attrs:
            if name.lower() == wanted:
                return value
        return None

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag == "article":
            if self._article_depth == 0:
                self._title_parts = []
                self._url = None
                self._in_heading = False
            self._article_depth += 1
            return
        if self._article_depth == 0:
            return
        if self._in_heading:
            if tag in ("br",):
                self._title_parts.append(" ")
            return
        if tag == "h2" and self._title_parts is not None and not self._title_parts:
            self._in_heading = True
        elif tag == "a" and self._url is None:
            href = self._get_attr(attrs, "href")
            if href is not None:
                self._url = href

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag.lower() not in ("br",):
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "article":
            if self._article_depth > 0:
                self._article_depth -= 1
                if self._article_depth == 0:
                    title = "".join(self._title_parts or []).strip()
                    self.results.append({"title": title, "url": self._url})
                    self._title_parts = None
                    self._url = None
                    self._in_heading = False
            return
        if self._article_depth == 0:
            return
        if tag == "h2":
            self._in_heading = False
        elif tag in ("p", "div", "section"):
            pass

    def handle_data(self, data):
        if self._article_depth and self._in_heading and self._title_parts is not None:
            self._title_parts.append(data)


def extract_articles(html):
    """Return a list of dicts, one per <article> element in document order.

    Each dict contains:
      "title": the whitespace-trimmed text of the article's <h2> heading
      "url":   the href of the article's first <a> link (or None)
    """
    if html is None:
        return []
    if isinstance(html, bytes):
        html = html.decode("utf-8", errors="replace")
    parser = _ArticleExtractor()
    parser.feed(html)
    parser.close()
    return parser.results
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:237` · Started `2026-12-11T20:43:27.565097+00:00` · Exit code `0`

```python
from bs4 import BeautifulSoup


def extract_articles(html):
    """Extract title and url from each article element in the given HTML.

    Returns a list of dictionaries in document order, each with:
      - 'title': the trimmed text of the article's h2 heading
      - 'url': the href of the article's first link
    """
    soup = BeautifulSoup(html, "html.parser")
    articles = []
    for article in soup.find_all("article"):
        h2 = article.find("h2")
        a = article.find("a")
        title = h2.get_text(strip=True) if h2 is not None else None
        url = a.get("href") if a is not None else None
        articles.append({"title": title, "url": url})
    return articles
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:238` · Started `2026-12-11T20:43:30.866731+00:00` · Exit code `0`

```python
from html.parser import HTMLParser


class _ArticleParser(HTMLParser):
    """Collects article elements in document order.

    For each <article> it records the trimmed text of its first <h2>
    heading and the href of its first <a> element.
    """

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.articles = []          # list of result dicts, document order
        self._article_depth = 0     # nesting level of <article>
        self._current = None        # result dict for the outermost open article
        self._h2_depth = 0          # nesting level of <h2>
        self._h2_parts = None       # text chunks collected for the current <h2>
        self._link_found = False    # first <a href> already captured

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            if self._article_depth == 0:
                self._current = {"title": None, "url": None}
                self.articles.append(self._current)
                self._link_found = False
            self._article_depth += 1
            return

        if self._article_depth == 0 or self._current is None:
            return

        if tag == "h2":
            if self._h2_depth == 0 and self._h2_parts is None:
                self._h2_parts = []
            self._h2_depth += 1
        elif tag == "a" and not self._link_found:
            href = dict(attrs).get("href")
            if href is not None:
                self._current["url"] = href
                self._link_found = True

    def handle_endtag(self, tag):
        if tag == "h2":
            if self._h2_depth > 0:
                self._h2_depth -= 1
            if self._h2_depth == 0 and self._h2_parts is not None:
                if self._current is not None and self._current["title"] is None:
                    self._current["title"] = "".join(self._h2_parts).strip()
                self._h2_parts = None
        elif tag == "article":
            if self._article_depth > 0:
                self._article_depth -= 1
            if self._article_depth == 0:
                if self._h2_depth > 0:      # unclosed <h2> inside the article
                    if self._current is not None and self._current["title"] is None:
                        self._current["title"] = "".join(self._h2_parts or []).strip()
                    self._h2_parts = None
                    self._h2_depth = 0
                self._current = None
                self._link_found = False

    def handle_data(self, data):
        if self._article_depth > 0 and self._h2_parts is not None:
            self._h2_parts.append(data)


def extract_articles(html):
    """Return one dict per <article> element, in document order.

    Each dict has a "title" key with the trimmed text of the article's
    first <h2> heading and a "url" key with the href of its first <a>
    element.  Missing headings/links are reported as None.
    """
    if not html:
        return []
    parser = _ArticleParser()
    parser.feed(html)
    parser.close()
    return parser.articles
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:239` · Started `2026-12-11T20:44:12.671943+00:00` · Exit code `0`

```python
from html.parser import HTMLParser


class _ArticleExtractor(HTMLParser):
    """Collects article elements: their h2 title and first link href."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.articles = []
        self._depth = 0
        self._current = None
        self._h2_depth = 0
        self._title_parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self._depth += 1
            if self._depth == 1:
                self._current = {"title": "", "url": None}
                self._title_parts = []
            return

        if self._depth == 0 or self._current is None:
            return

        if tag == "h2":
            self._h2_depth += 1
        elif tag == "a":
            if self._current["url"] is None:
                href = dict(attrs).get("href")
                if href is not None:
                    self._current["url"] = href

    def handle_endtag(self, tag):
        if tag == "article":
            if self._depth > 0:
                self._depth -= 1
            if self._depth == 0 and self._current is not None:
                self._current["title"] = "".join(self._title_parts).strip()
                self.articles.append(self._current)
                self._current = None
                self._title_parts = []
            return

        if self._current is None:
            return

        if tag == "h2" and self._h2_depth > 0:
            self._h2_depth -= 1

    def handle_data(self, data):
        if self._current is not None and self._h2_depth > 0:
            self._title_parts.append(data)

    def handle_startendtag(self, tag, attrs):
        # Treat self-closing tags as start+end; article won't be created.
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)


def extract_articles(html):
    """Extract articles from HTML.

    Returns a list of dicts (in document order), each with:
      - "title": trimmed text of the article's h2 heading
      - "url": href of the article's first link
    """
    parser = _ArticleExtractor()
    parser.feed(html)
    parser.close()
    return parser.articles
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:240` · Started `2026-12-11T20:44:32.353123+00:00` · Exit code `0`

```python
"""Extract article titles and links from an HTML document."""

from html.parser import HTMLParser


class _ArticleParser(HTMLParser):
    """Collect, in document order, one record per <article> element."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []       # open <article> records, innermost last
        self.articles = []    # records in document order
        self._h2_text = None  # buffer while inside an <h2>

    @staticmethod
    def _attr(attrs, name):
        for key, value in attrs:
            if key and key.lower() == name:
                return value
        return None

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag == "article":
            record = {"title": None, "url": None}
            self.stack.append(record)
            self.articles.append(record)
        elif tag == "h2":
            if self._h2_text is None:
                self._h2_text = []
        elif tag == "a" and self.stack:
            href = self._attr(attrs, "href")
            if href is not None:
                # First link of the article and of any still-open ancestor.
                for record in self.stack:
                    if record["url"] is None:
                        record["url"] = href

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        tag = tag.lower()
        if tag in ("article", "h2"):
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "article":
            if self.stack:
                self.stack.pop()
        elif tag == "h2" and self._h2_text is not None:
            text = "".join(self._h2_text).strip()
            self._h2_text = None
            for record in self.stack:
                if record["title"] is None:
                    record["title"] = text

    def handle_data(self, data):
        if self._h2_text is not None:
            self._h2_text.append(data)


def extract_articles(html):
    """Return one {'title', 'url'} dict per <article>, in document order.

    ``title`` is the stripped text of the article's first <h2> (None if
    absent) and ``url`` is the href of its first <a> link (None if absent).
    """
    if html is None:
        return []
    if isinstance(html, (bytes, bytearray)):
        html = bytes(html).decode("utf-8", "replace")
    parser = _ArticleParser()
    parser.feed(html)
    parser.close()
    return [
        {"title": record["title"], "url": record["url"]}
        for record in parser.articles
    ]
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "<main><article><h2>Weekly notes</h2><a href=\"/notes\">Read</a></article><article><h2>Release guide</h2><a href=\"/guide\">Read</a></article></main>"
    ]
  }
]
```

## DEV03

### Task description

```text
Implement paginate_url(url, page). Return the supplied URL with its page query parameter set to the given positive integer. Add page when it is absent. Preserve the other query parameters in order and keep the fragment.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement paginate_url(url, page). Return the supplied URL with its page query parameter set to the given positive integer. Add page when it is absent. Preserve the other query parameters in order and keep the fragment.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement paginate_url(url, page). Return the supplied URL with its page query parameter set to the given positive integer. Add page when it is absent. Preserve the other query parameters in order and keep the fragment.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:241` · Started `2026-12-11T20:46:04.308765+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to *page*.

    The ``page`` parameter is added if absent, existing query parameters are
    preserved in their original order, and the URL fragment is kept intact.
    """
    page = int(page)
    if page <= 0:
        raise ValueError("page must be a positive integer")

    scheme, netloc, path, query, fragment = urlsplit(url)

    # Rebuild the query string, replacing or appending the page parameter
    # while preserving the order of the other parameters.
    params = [(key, value) for key, value in parse_qsl(query, keep_blank_values=True)]

    for index, (key, _) in enumerate(params):
        if key == "page":
            params[index] = (key, str(page))
            break
    else:
        params.append(("page", str(page)))

    new_query = urlencode(params)

    return urlunsplit((scheme, netloc, path, new_query, fragment))
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:242` · Started `2026-12-11T20:46:10.510647+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to *page*.

    ``page`` must be a positive integer (bools are rejected).  Any existing
    ``page`` parameter is replaced in place, so the relative order of all
    other query parameters is preserved; if ``page`` is absent it is
    appended at the end of the query string.  The fragment (and everything
    else about the URL) is kept unchanged.
    """
    if isinstance(page, bool) or not isinstance(page, int):
        raise TypeError("page must be an integer")
    if page <= 0:
        raise ValueError("page must be a positive integer")

    parts = urlsplit(url)
    query = parse_qsl(parts.query, keep_blank_values=True)

    new_query = []
    replaced = False
    for key, value in query:
        if key == "page":
            if not replaced:
                new_query.append((key, str(page)))
                replaced = True
            # drop any duplicate page parameters
        else:
            new_query.append((key, value))

    if not replaced:
        new_query.append(("page", str(page)))

    return urlunsplit((parts.scheme, parts.netloc, parts.path,
                       urlencode(new_query), parts.fragment))
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:243` · Started `2026-12-11T20:46:17.702813+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return `url` with its `page` query parameter set to the positive integer `page`.

    The `page` parameter is added if absent. Other query parameters are
    preserved in order, and the fragment is kept intact.
    """
    page_str = str(int(page))
    if page_str != str(page) or page <= 0:
        raise ValueError("page must be a positive integer")

    scheme, netloc, path, query, fragment = urlsplit(url)
    pairs = parse_qsl(query, keep_blank_values=True)

    new_pairs = []
    found = False
    for key, value in pairs:
        if key == "page":
            if not found:
                new_pairs.append((key, page_str))
                found = True
            # Skip duplicate page params so only the first occurrence is kept.
        else:
            new_pairs.append((key, value))

    if not found:
        new_pairs.append(("page", page_str))

    return urlunsplit((scheme, netloc, path, urlencode(new_pairs), fragment))
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:244` · Started `2026-12-11T20:46:24.093254+00:00` · Exit code `0`

```python
def paginate_url(url, page):
    '''Return *url* with its ``page`` query parameter set to *page*.

    If a ``page`` parameter already exists it is replaced in place, so the
    relative order of the other query parameters is preserved.  If it is
    absent, ``page=<n>`` is appended to the query string.  Every other part
    of the URL, including the fragment, is left untouched.

    Raises ValueError if *page* is not a positive integer.
    '''
    if isinstance(page, bool) or not isinstance(page, int) or page < 1:
        raise ValueError('page must be a positive integer')

    # Split off the fragment first: it may itself contain '?' or '&'.
    hash_pos = url.find('#')
    if hash_pos == -1:
        base, fragment = url, ''
    else:
        base, fragment = url[:hash_pos], url[hash_pos:]

    query_pos = base.find('?')
    if query_pos == -1:
        return '%s?page=%d%s' % (base, page, fragment)

    head, query = base[:query_pos], base[query_pos + 1:]

    if not query:
        return '%s?page=%d%s' % (head, page, fragment)

    parts = query.split('&')
    found = False
    for i, part in enumerate(parts):
        if part.split('=', 1)[0] == 'page':
            parts[i] = 'page=%d' % page
            found = True
    if not found:
        parts.append('page=%d' % page)

    return '%s?%s%s' % (head, '&'.join(parts), fragment)
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:245` · Started `2026-12-11T20:46:59.638267+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Set the 'page' query parameter of *url* to *page*.

    The other query parameters keep their relative order, and the
    fragment (if any) is preserved. If 'page' is absent it is appended
    at the end of the query string; if present, its value is replaced
    in place.
    """
    parts = urlsplit(url)
    pairs = parse_qsl(parts.query, keep_blank_values=True)

    page_str = str(page)
    new_pairs = []
    found = False
    for key, value in pairs:
        if key == "page":
            if not found:
                new_pairs.append((key, page_str))
                found = True
            # Skip duplicate 'page' entries beyond the first.
        else:
            new_pairs.append((key, value))

    if not found:
        new_pairs.append(("page", page_str))

    query = urlencode(new_pairs)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, query, parts.fragment))
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:246` · Started `2026-12-11T20:47:06.978048+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to *page*.

    If the ``page`` parameter is absent it is appended. All other query
    parameters keep their original order and the URL fragment is preserved.
    """
    if not isinstance(page, int) or isinstance(page, bool) or page <= 0:
        raise ValueError("page must be a positive integer")

    parts = urlsplit(url)
    query_pairs = parse_qsl(parts.query, keep_blank_values=True)

    updated = False
    new_pairs = []
    for key, value in query_pairs:
        if key == "page":
            if not updated:
                new_pairs.append((key, str(page)))
                updated = True
            # drop any duplicate page parameters
        else:
            new_pairs.append((key, value))
    if not updated:
        new_pairs.append(("page", str(page)))

    new_query = urlencode(new_pairs)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, new_query, parts.fragment))
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:247` · Started `2026-12-11T20:47:13.518286+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return `url` with its `page` query parameter set to `page`.

    The page parameter is added when absent. All other query parameters
    are preserved in their original order, and the fragment is kept.
    """
    split = urlsplit(url)
    query_pairs = parse_qsl(split.query, keep_blank_values=True)
    new_pairs = []
    found = False
    for key, value in query_pairs:
        if key == "page":
            if not found:
                new_pairs.append((key, str(page)))
                found = True
            # Drop any duplicate page parameters beyond the first.
        else:
            new_pairs.append((key, value))
    if not found:
        new_pairs.append(("page", str(page)))
    return urlunsplit((split.scheme, split.netloc, split.path, urlencode(new_pairs), split.fragment))
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:248` · Started `2026-12-11T20:47:17.467257+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, unquote_plus


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to *page*.

    The ``page`` parameter is appended when absent, existing ``page``
    parameters are replaced, all other query parameters are preserved
    in their original order (and original encoding), and the URL
    fragment is kept intact.

    :param url:    the URL to modify
    :param page:   a positive integer page number
    :raises ValueError: if ``page`` is not a positive integer
    """
    page = int(page)
    if page < 1:
        raise ValueError("page must be a positive integer")

    parts = urlsplit(url)

    if parts.query:
        segments = parts.query.split("&")
    else:
        segments = []

    # Drop any existing 'page' parameter(s), keep everything else as-is.
    kept = [
        seg
        for seg in segments
        if seg == "" or unquote_plus(seg.split("=", 1)[0]) != "page"
    ]
    kept.append("page={}".format(page))

    query = "&".join(seg for seg in kept if seg != "")
    if segments and segments[-1] == "" and not query.endswith("&"):
        query += "&"

    return urlunsplit(
        (parts.scheme, parts.netloc, parts.path, query, parts.fragment)
    )
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:249` · Started `2026-12-11T20:47:38.030292+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to the given positive
    integer.

    Other query parameters are preserved in their original order, and the
    fragment (if any) is kept intact.
    """
    if not isinstance(page, int) or page <= 0:
        raise ValueError("page must be a positive integer")

    scheme, netloc, path, query, fragment = urlsplit(url)

    pairs = parse_qsl(query, keep_blank_values=True)
    new_pairs = []
    replaced = False
    for key, value in pairs:
        if key == "page":
            if not replaced:
                new_pairs.append((key, str(page)))
                replaced = True
            # skip any duplicate page entries
        else:
            new_pairs.append((key, value))
    if not replaced:
        new_pairs.append(("page", str(page)))

    return urlunsplit((scheme, netloc, path, urlencode(new_pairs), fragment))
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:250` · Started `2026-12-11T20:47:43.754355+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to *page*.

    The page parameter is added when absent, all other query parameters are
    preserved in their original order, and the fragment is kept.
    """
    if not isinstance(page, int) or isinstance(page, bool) or page <= 0:
        raise ValueError("page must be a positive integer")

    parts = urlsplit(url)
    query = parse_qsl(parts.query, keep_blank_values=True)

    new_query = []
    replaced = False
    for key, value in query:
        if key == "page" and not replaced:
            new_query.append((key, str(page)))
            replaced = True
        else:
            new_query.append((key, value))
    if not replaced:
        new_query.append(("page", str(page)))

    return urlunsplit((parts.scheme, parts.netloc, parts.path,
                       urlencode(new_query), parts.fragment))
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:251` · Started `2026-12-11T20:47:49.761036+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to *page*.

    The other query parameters keep their relative order, and the
    fragment (if any) is preserved.
    """
    page = int(page)
    if page <= 0:
        raise ValueError("page must be a positive integer")

    scheme, netloc, path, query, fragment = urlsplit(url)

    pairs = parse_qsl(query, keep_blank_values=True)
    new_pairs = []
    replaced = False
    for key, value in pairs:
        if key == "page":
            if not replaced:
                new_pairs.append((key, str(page)))
                replaced = True
            # Drop any duplicate 'page' parameters.
        else:
            new_pairs.append((key, value))

    if not replaced:
        new_pairs.append(("page", str(page)))

    return urlunsplit((scheme, netloc, path, urlencode(new_pairs), fragment))
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:252` · Started `2026-12-11T20:47:53.500694+00:00` · Exit code `0`

```python
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def paginate_url(url, page):
    """Return *url* with its ``page`` query parameter set to *page*.

    The ``page`` parameter is added when absent. Other query parameters are
    preserved in their original order, and the fragment is kept.

    Args:
        url: The URL to modify.
        page: A positive integer page number.

    Returns:
        The URL as a string with ``page`` set accordingly.

    Raises:
        TypeError: If *page* is not an ``int``.
        ValueError: If *page* is not a positive integer.
    """
    if isinstance(page, bool) or not isinstance(page, int):
        raise TypeError("page must be an integer")
    if page <= 0:
        raise ValueError("page must be a positive integer")

    parts = urlsplit(url)
    query_params = parse_qsl(parts.query, keep_blank_values=True)

    new_query_params = []
    page_seen = False
    for key, value in query_params:
        if key == "page":
            if not page_seen:
                new_query_params.append((key, str(page)))
                page_seen = True
            # Skip any duplicate 'page' entries.
        else:
            new_query_params.append((key, value))

    if not page_seen:
        new_query_params.append(("page", str(page)))

    new_query = urlencode(new_query_params)

    return urlunsplit((parts.scheme, parts.netloc, parts.path, new_query, parts.fragment))
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "https://example.test/articles?topic=python&page=2#entries",
      3
    ]
  }
]
```

## DEV04

### Task description

```text
Implement elapsed_seconds(start, end). Given two ISO 8601 timestamp strings with explicit UTC offsets and second precision, return the integer number of seconds from start to end.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | unscorable | — | 0 |

### Exact prompts

#### Prompt 1

```text
Implement elapsed_seconds(start, end). Given two ISO 8601 timestamp strings with explicit UTC offsets and second precision, return the integer number of seconds from start to end.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement elapsed_seconds(start, end). Given two ISO 8601 timestamp strings with explicit UTC offsets and second precision, return the integer number of seconds from start to end.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:253` · Started `2026-12-11T20:48:00.768099+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start, end):
    """Return the integer number of seconds between two ISO 8601 timestamps.

    Both timestamps must include an explicit UTC offset (e.g. '+02:00')
    and may use 'Z' to denote UTC.
    """
    def parse(ts):
        # datetime.fromisoformat does not accept 'Z' before Python 3.11
        if isinstance(ts, str) and ts.endswith(('Z', 'z')):
            ts = ts[:-1] + '+00:00'
        dt = datetime.fromisoformat(ts)
        if dt.tzinfo is None:
            raise ValueError("timestamp must include an explicit UTC offset")
        return dt

    delta = parse(end) - parse(start)
    return int(delta.total_seconds())
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:254` · Started `2026-12-11T20:48:05.698169+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start: str, end: str) -> int:
    """Return the integer number of seconds from `start` to `end`.

    Both arguments must be ISO 8601 timestamp strings with an explicit
    UTC offset and second precision, e.g. '2023-01-01T12:00:00+02:00'.
    The returned value is positive when `end` is later than `start`.
    """
    start_dt = datetime.strptime(start, "%Y-%m-%dT%H:%M:%S%z")
    end_dt = datetime.strptime(end, "%Y-%m-%dT%H:%M:%S%z")
    return int((end_dt - start_dt).total_seconds())
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:255` · Started `2026-12-11T20:48:10.625726+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start: str, end: str) -> int:
    """Return the integer number of seconds from start to end.

    Both arguments are ISO 8601 timestamp strings with explicit UTC
    offsets and second precision (e.g. '2024-01-01T00:00:00+00:00').
    """
    start_dt = datetime.fromisoformat(start)
    end_dt = datetime.fromisoformat(end)
    return int((end_dt - start_dt).total_seconds())
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:256` · Started `2026-12-11T20:48:14.726374+00:00` · Exit code `0`

```python
import re
from datetime import datetime, timezone, timedelta

# Matches: YYYY-MM-DDTHH:MM:SS followed by an explicit UTC offset ("Z"/"z" or +HH:MM / -HH:MM)
_TIMESTAMP_RE = re.compile(
    r"^(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"
    r"[Tt ](?P<hour>\d{2}):(?P<minute>\d{2}):(?P<second>\d{2})"
    r"(?P<offset>[Zz]|[+-]\d{2}:\d{2})$"
)


def _parse_timestamp(value):
    """Parse an ISO 8601 timestamp with second precision and an explicit UTC offset."""
    if not isinstance(value, str):
        raise TypeError("timestamps must be strings")

    match = _TIMESTAMP_RE.match(value)
    if match is None:
        raise ValueError("invalid ISO 8601 timestamp with explicit UTC offset: %r" % (value,))

    parts = match.groupdict()
    offset = parts["offset"]

    if offset in ("Z", "z"):
        tz = timezone.utc
    else:
        sign = 1 if offset[0] == "+" else -1
        hours = int(offset[1:3])
        minutes = int(offset[4:6])
        if hours > 23 or minutes > 59:
            raise ValueError("invalid UTC offset in timestamp: %r" % (value,))
        tz = timezone(sign * timedelta(hours=hours, minutes=minutes))

    try:
        return datetime(
            int(parts["year"]),
            int(parts["month"]),
            int(parts["day"]),
            int(parts["hour"]),
            int(parts["minute"]),
            int(parts["second"]),
            tzinfo=tz,
        )
    except ValueError as exc:
        raise ValueError("invalid ISO 8601 timestamp: %r" % (value,)) from exc


def elapsed_seconds(start, end):
    """Return the integer number of seconds from `start` to `end`.

    Both arguments are ISO 8601 timestamp strings with second precision and an
    explicit UTC offset, e.g. "2023-06-15T10:30:00+02:00" or
    "2023-06-15T08:30:00Z".  Negative values are returned when `end` is
    earlier than `start`.
    """
    delta = _parse_timestamp(end) - _parse_timestamp(start)
    # Exact integer arithmetic (timedelta stores days/seconds/microseconds as ints)
    return delta.days * 86400 + delta.seconds
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:257` · Started `2026-12-11T20:48:43.439966+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start, end):
    """Return the integer number of seconds from start to end.

    Both arguments are ISO 8601 timestamp strings with explicit UTC offsets
    and second precision (e.g. '2024-01-15T10:30:00+02:00').
    """
    def parse(ts):
        # Support trailing 'Z' designator for UTC (fromisoformat in older
        # Python versions does not accept it).
        if ts.endswith('Z') or ts.endswith('z'):
            ts = ts[:-1] + '+00:00'
        return datetime.fromisoformat(ts)

    start_dt = parse(start)
    end_dt = parse(end)
    return int((end_dt - start_dt).total_seconds())
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:258` · Started `2026-12-11T20:48:48.193858+00:00` · Exit code `0`

```python
import re
from datetime import datetime, timezone, timedelta

# Matches ISO 8601 timestamps with second precision and an explicit UTC offset,
# e.g. 2024-01-15T10:30:00Z, 2024-01-15T10:30:00+05:30, 2024-01-15T10:30:00-0400
_TS_RE = re.compile(
    r"^(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})T"
    r"(?P<hour>\d{2}):(?P<minute>\d{2}):(?P<second>\d{2})"
    r"(?P<offset>Z|z|[+-]\d{2}:?\d{2}|[+-]\d{2})$"
)


def _parse_timestamp(ts: str) -> datetime:
    """Parse an ISO 8601 timestamp with explicit UTC offset into an aware datetime."""
    m = _TS_RE.match(ts)
    if not m:
        raise ValueError("invalid ISO 8601 timestamp: {!r}".format(ts))

    offset = m.group("offset")
    if offset in ("Z", "z"):
        tz = timezone.utc
    else:
        sign = 1 if offset[0] == "+" else -1
        digits = offset[1:].replace(":", "")
        hours = int(digits[:2])
        minutes = int(digits[2:4]) if len(digits) >= 4 else 0
        tz = timezone(sign * timedelta(hours=hours, minutes=minutes))

    return datetime(
        int(m.group("year")),
        int(m.group("month")),
        int(m.group("day")),
        int(m.group("hour")),
        int(m.group("minute")),
        int(m.group("second")),
        tzinfo=tz,
    )


def elapsed_seconds(start: str, end: str) -> int:
    """Return the integer number of seconds from `start` to `end`.

    Both arguments must be ISO 8601 timestamp strings with second precision
    and an explicit UTC offset (e.g. '2024-01-15T10:30:00Z' or
    '2024-01-15T10:30:00+05:30').
    """
    delta = _parse_timestamp(end) - _parse_timestamp(start)
    return int(delta.total_seconds())
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:259` · Started `2026-12-11T20:49:05.983984+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start, end):
    """Return the integer number of seconds from start to end.

    Both arguments are ISO 8601 timestamp strings with explicit UTC offsets
    and second precision, e.g. '2026-12-11T08:00:00+00:00'.
    """
    start_dt = datetime.fromisoformat(start)
    end_dt = datetime.fromisoformat(end)
    return int((end_dt - start_dt).total_seconds())
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:260` · Started `2026-12-11T20:49:08.467572+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start: str, end: str) -> int:
    """Return the integer number of seconds from `start` to `end`.

    Both arguments are ISO 8601 timestamp strings with an explicit UTC
    offset and second precision, e.g. ``2024-01-01T12:00:00+00:00`` or
    ``2024-01-01T07:30:00-05:00``.
    """

    def _parse(ts: str) -> datetime:
        s = ts.strip()
        # Tolerate the ``Z`` (UTC) designator for offsets like ``+00:00``.
        if s.endswith(("Z", "z")):
            s = s[:-1] + "+00:00"
        dt = datetime.fromisoformat(s)
        if dt.tzinfo is None:
            raise ValueError(f"missing explicit UTC offset: {ts!r}")
        return dt

    start_dt = _parse(start)
    end_dt = _parse(end)
    return int((end_dt - start_dt).total_seconds())
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:261` · Started `2026-12-11T20:49:29.352341+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start, end):
    """Return the integer number of seconds from start to end.

    Both arguments are ISO 8601 timestamp strings with explicit UTC offsets
    and second precision, e.g. '2024-01-01T12:00:00+00:00'.
    """
    start_dt = datetime.fromisoformat(start)
    end_dt = datetime.fromisoformat(end)
    return int((end_dt - start_dt).total_seconds())
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:262` · Started `2026-12-11T20:49:31.966531+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start: str, end: str) -> int:
    """Return the integer number of seconds from `start` to `end`.

    Both arguments are ISO 8601 timestamp strings with second precision
    and an explicit UTC offset (e.g. '2023-01-01T12:00:00+02:00' or
    '2023-01-01T12:00:00-05:00'). The result is `end - start` in
    seconds; it is negative if `end` precedes `start`.
    """
    fmt = "%Y-%m-%dT%H:%M:%S%z"
    start_dt = datetime.strptime(start, fmt)
    end_dt = datetime.strptime(end, fmt)
    return int((end_dt - start_dt).total_seconds())
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:263` · Started `2026-12-11T20:49:37.778512+00:00` · Exit code `0`

```python
from datetime import datetime


def elapsed_seconds(start: str, end: str) -> int:
    """Return the integer number of seconds from start to end.

    Both arguments are ISO 8601 timestamp strings with explicit UTC offsets
    and second precision (e.g. '2024-01-15T10:30:00+00:00').
    """
    def parse(ts: str) -> datetime:
        # Python < 3.11 does not accept the 'Z' suffix; normalize it.
        if ts.endswith("Z") or ts.endswith("z"):
            ts = ts[:-1] + "+00:00"
        return datetime.fromisoformat(ts)

    delta = parse(end) - parse(start)
    return int(delta.total_seconds())
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:264` · Started `2026-12-11T20:49:41.454865+00:00` · Exit code `0`

Recorded model text from an unaccepted reply.

```text
<tool_call><function=bash><parameter=command>python3 -c "
from datetime import datetime, timezone
def elapsed_seconds(start, end):
    fmt = '%Y-%m-%dT%H:%M:%S%z'
    return int((datetime.strptime(end, fmt) - datetime.strptime(start, fmt)).total_seconds())
print(elapsed_seconds('2024-01-01T00:00:00+00:00','2024-01-02T01:02:03+00:00'))
print(elapsed_seconds('2024-01-01T00:00:00+02:00','2024-01-01T00:00:00-05:00'))
"</parameter><parameter=description>Test ISO 8601 elapsed seconds logic</parameter></function></tool_call>
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "2026-05-20T09:00:00-04:00",
      "2026-05-20T13:45:00+00:00"
    ]
  }
]
```

## DEV05

### Task description

```text
Implement parse_report_args(args) for a list of CLI argument tokens without the program name. Parse the positional report name, the integer value after --limit, and the presence of --verbose. Return a dictionary with the keys report, limit, and verbose. The defaults are 10 for limit and false for verbose.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement parse_report_args(args) for a list of CLI argument tokens without the program name. Parse the positional report name, the integer value after --limit, and the presence of --verbose. Return a dictionary with the keys report, limit, and verbose. The defaults are 10 for limit and false for verbose.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement parse_report_args(args) for a list of CLI argument tokens without the program name. Parse the positional report name, the integer value after --limit, and the presence of --verbose. Return a dictionary with the keys report, limit, and verbose. The defaults are 10 for limit and false for verbose.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:265` · Started `2026-12-11T20:49:47.253024+00:00` · Exit code `0`

```python
import argparse


def parse_report_args(args):
    parser = argparse.ArgumentParser(prog='report')
    parser.add_argument('report')
    parser.add_argument('--limit', type=int, default=10)
    parser.add_argument('--verbose', action='store_true', default=False)
    ns = parser.parse_args(args)
    return {'report': ns.report, 'limit': ns.limit, 'verbose': ns.verbose}
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:266` · Started `2026-12-11T20:49:50.021975+00:00` · Exit code `0`

```python
def parse_report_args(args):
    """Parse CLI argument tokens (without the program name).

    Supported arguments:
      * a positional token -> report name
      * --limit <int>      -> integer limit (default 10)
      * --verbose          -> boolean flag (default False)

    Args:
        args (list): list of CLI argument strings, e.g.
            ['sales', '--limit', '25', '--verbose']

    Returns:
        dict: {'report': <str or None>, 'limit': <int>, 'verbose': <bool>}

    Raises:
        ValueError: if --limit is missing its value or is not an integer.
        ValueError: if --limit is specified more than once.
        ValueError: if more than one positional report name is given.
    """
    report = None
    limit = 10
    verbose = False

    if args is None:
        args = []

    i = 0
    n = len(args)
    limit_seen = False
    while i < n:
        token = args[i]

        if token == '--limit':
            if limit_seen:
                raise ValueError("duplicate --limit argument")
            if i + 1 >= n:
                raise ValueError("--limit requires an integer value")
            raw = args[i + 1]
            try:
                limit = int(raw)
            except (TypeError, ValueError):
                raise ValueError("--limit requires an integer value, got %r" % (raw,))
            limit_seen = True
            i += 2
            continue

        if token.startswith('--limit='):
            if limit_seen:
                raise ValueError("duplicate --limit argument")
            raw = token.split('=', 1)[1]
            try:
                limit = int(raw)
            except (TypeError, ValueError):
                raise ValueError("--limit requires an integer value, got %r" % (raw,))
            limit_seen = True
            i += 1
            continue

        if token == '--verbose':
            verbose = True
            i += 1
            continue

        if token.startswith('-') and token != '-':
            raise ValueError("unknown option: %s" % (token,))

        # positional: report name
        if report is not None:
            raise ValueError("unexpected extra positional argument: %s" % (token,))
        report = token
        i += 1

    return {'report': report, 'limit': limit, 'verbose': verbose}
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:267` · Started `2026-12-11T20:49:59.480029+00:00` · Exit code `0`

```python
import argparse


def parse_report_args(args):
    parser = argparse.ArgumentParser(prog="report", add_help=False)
    parser.add_argument("report")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--verbose", action="store_true", default=False)
    namespace = parser.parse_args(args)
    return {
        "report": namespace.report,
        "limit": namespace.limit,
        "verbose": namespace.verbose,
    }
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:268` · Started `2026-12-11T20:50:01.915280+00:00` · Exit code `0`

```python
def parse_report_args(args):
    """Parse CLI argument tokens (without the program name).

    Expected tokens:
      - a positional token for the report name
      - --limit <int>       (default: 10)
      - --verbose           (default: False)

    Returns:
      dict with keys 'report', 'limit', and 'verbose'.
    """
    report = None
    limit = 10
    verbose = False

    i = 0
    while i < len(args):
        token = args[i]
        if token == "--limit":
            if i + 1 >= len(args):
                raise ValueError("--limit requires an integer value")
            try:
                limit = int(args[i + 1])
            except (TypeError, ValueError):
                raise ValueError("--limit requires an integer value, got %r" % (args[i + 1],))
            i += 2
        elif token == "--verbose":
            verbose = True
            i += 1
        else:
            if token.startswith("--"):
                raise ValueError("Unknown option: %r" % (token,))
            if report is None:
                report = token
            else:
                raise ValueError("Unexpected extra argument: %r" % (token,))
            i += 1

    return {"report": report, "limit": limit, "verbose": verbose}
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:269` · Started `2026-12-11T20:50:09.044080+00:00` · Exit code `0`

```python
def parse_report_args(args):
    """Parse CLI argument tokens (without the program name) for a report command.

    Parses the positional report name, the integer value after --limit,
    and the presence of the --verbose flag.

    Args:
        args: A list of CLI argument tokens (strings), excluding the program name.

    Returns:
        A dictionary with keys:
            - 'report': the positional report name (str), or None if absent.
            - 'limit': the integer value following --limit (default 10).
            - 'verbose': True if --verbose is present, otherwise False.

    Raises:
        ValueError: if the --limit value is not a valid integer or is missing.
    """
    report = None
    limit = 10
    verbose = False

    i = 0
    n = len(args)
    while i < n:
        token = args[i]
        if token == "--limit":
            if i + 1 >= n:
                raise ValueError("--limit requires an integer value")
            try:
                limit = int(args[i + 1])
            except ValueError:
                raise ValueError(
                    "invalid value for --limit: %r is not an integer" % (args[i + 1],)
                )
            i += 2
        elif token == "--verbose":
            verbose = True
            i += 1
        elif report is None:
            report = token
            i += 1
        else:
            raise ValueError("unexpected argument: %r" % (token,))

    return {"report": report, "limit": limit, "verbose": verbose}
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:270` · Started `2026-12-11T20:50:14.255665+00:00` · Exit code `0`

```python
def parse_report_args(args):
    """Parse CLI argument tokens (without the program name).

    Recognizes:
      * the positional report name (first non-flag token),
      * an integer value following ``--limit`` (or ``--limit=N``),
      * the presence of ``--verbose``.

    Returns:
        dict with keys ``report``, ``limit`` and ``verbose``.
        Defaults: limit=10, verbose=False (report is None if absent).
    """
    report = None
    limit = 10
    verbose = False

    i = 0
    n = len(args)
    while i < n:
        token = args[i]

        if token == "--limit":
            i += 1
            if i >= n:
                raise ValueError("--limit requires an integer value")
            limit = int(args[i])
        elif token.startswith("--limit="):
            limit = int(token.split("=", 1)[1])
        elif token == "--verbose":
            verbose = True
        elif not token.startswith("-") and report is None:
            # First positional argument is the report name.
            report = token
        # Unrecognized tokens are ignored.

        i += 1

    return {"report": report, "limit": limit, "verbose": verbose}
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:271` · Started `2026-12-11T20:50:57.653876+00:00` · Exit code `0`

```python
import argparse


def parse_report_args(args):
    """Parse CLI argument tokens (without the program name) for a report.

    Recognizes:
      - positional report name
      - --limit followed by an integer value (default 10)
      - --verbose flag (default False)

    Returns a dict with keys: report, limit, verbose.
    """
    parser = argparse.ArgumentParser(prog="report")
    parser.add_argument("report")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--verbose", action="store_true", default=False)
    parsed = parser.parse_args(args)
    return {
        "report": parsed.report,
        "limit": parsed.limit,
        "verbose": parsed.verbose,
    }
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:272` · Started `2026-12-11T20:51:00.694469+00:00` · Exit code `0`

```python
def parse_report_args(args):
    report = None
    limit = 10
    verbose = False
    i = 0
    while i < len(args):
        token = args[i]
        if token == "--limit":
            if i + 1 >= len(args):
                raise ValueError("--limit requires a value")
            try:
                limit = int(args[i + 1])
            except ValueError:
                raise ValueError("--limit expects an integer, got %r" % (args[i + 1],))
            i += 2
        elif token.startswith("--limit="):
            try:
                limit = int(token.split("=", 1)[1])
            except ValueError:
                raise ValueError("--limit expects an integer, got %r" % (token,))
            i += 1
        elif token == "--verbose":
            verbose = True
            i += 1
        elif token.startswith("-"):
            i += 1
        else:
            if report is None:
                report = token
            i += 1
    return {"report": report, "limit": limit, "verbose": verbose}
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:273` · Started `2026-12-11T20:51:25.345898+00:00` · Exit code `0`

```python
import argparse


def parse_report_args(args):
    """Parse CLI argument tokens (without the program name) for a report command.

    Positional:
        report: the report name (first positional argument).

    Optional:
        --limit <int>: integer value following --limit (default 10).
        --verbose: flag whose presence sets verbose to True (default False).

    Returns:
        dict with keys 'report', 'limit', and 'verbose'.
    """
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("report")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--verbose", action="store_true")
    ns = parser.parse_args(args)
    return {"report": ns.report, "limit": ns.limit, "verbose": ns.verbose}
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:274` · Started `2026-12-11T20:51:31.861277+00:00` · Exit code `0`

```python
def parse_report_args(args):
    """Parse CLI argument tokens (without the program name).

    Recognized:
      * a single positional token -> report name (None if absent)
      * --limit VALUE  or  --limit=VALUE  -> integer, default 10
      * --verbose  -> boolean flag, default False

    Returns:
        dict with keys 'report', 'limit', 'verbose'.

    Raises:
        ValueError: for a missing/non-integer --limit value, an unknown
                    option, or more than one positional argument.
    """
    report = None
    limit = 10
    verbose = False

    i = 0
    n = len(args)
    while i < n:
        token = args[i]

        if token == "--verbose":
            verbose = True
            i += 1

        elif token == "--limit":
            if i + 1 >= n:
                raise ValueError("--limit requires an integer value")
            raw = args[i + 1]
            try:
                limit = int(raw)
            except (TypeError, ValueError):
                raise ValueError("--limit requires an integer value, got %r" % (raw,))
            i += 2

        elif token.startswith("--limit="):
            raw = token.split("=", 1)[1]
            try:
                limit = int(raw)
            except (TypeError, ValueError):
                raise ValueError("--limit requires an integer value, got %r" % (raw,))
            i += 1

        elif token.startswith("-") and token != "-":
            raise ValueError("unknown option: %r" % (token,))

        else:
            if report is not None:
                raise ValueError("unexpected extra argument: %r" % (token,))
            report = token
            i += 1

    return {"report": report, "limit": limit, "verbose": verbose}
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:275` · Started `2026-12-11T20:51:58.153239+00:00` · Exit code `0`

```python
import argparse


def parse_report_args(args):
    """Parse a list of CLI argument tokens (without the program name).

    Supports:
      - positional report name
      - --limit <int>   (default: 10)
      - --verbose flag  (default: False)

    Returns a dict with keys: report, limit, verbose.
    """
    parser = argparse.ArgumentParser(prog="report")
    parser.add_argument("report")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--verbose", action="store_true")

    parsed = parser.parse_args(list(args))

    return {
        "report": parsed.report,
        "limit": parsed.limit,
        "verbose": parsed.verbose,
    }
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:276` · Started `2026-12-11T20:52:01.692053+00:00` · Exit code `0`

```python
def parse_report_args(args):
    """Parse CLI argument tokens (no program name).

    Recognises the positional report name, ``--limit <int>`` (or
    ``--limit=<int>``) and the ``--verbose`` flag.  Unknown option tokens
    are ignored.  Defaults: limit=10, verbose=False.

    Returns a dict with keys ``report``, ``limit`` and ``verbose``.
    """
    args = [] if args is None else args
    report = None
    limit = 10
    verbose = False

    i = 0
    while i < len(args):
        token = args[i]

        if token == "--":
            # everything after "--" is positional
            i += 1
            while i < len(args):
                if report is None:
                    report = args[i]
                i += 1
            break

        if token == "--verbose":
            verbose = True
            i += 1
        elif token == "--limit":
            if i + 1 >= len(args):
                raise ValueError("--limit requires an integer value")
            raw = args[i + 1]
            try:
                limit = int(raw)
            except (TypeError, ValueError):
                raise ValueError("--limit expects an integer, got {!r}".format(raw))
            i += 2
        elif token.startswith("--limit="):
            raw = token.split("=", 1)[1]
            try:
                limit = int(raw)
            except (TypeError, ValueError):
                raise ValueError("--limit expects an integer, got {!r}".format(raw))
            i += 1
        elif token.startswith("-") and token != "-":
            i += 1  # unknown option: ignore
        else:
            if report is None:
                report = token
            i += 1

    return {"report": report, "limit": limit, "verbose": verbose}
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      [
        "weekly",
        "--limit",
        "5",
        "--verbose"
      ]
    ]
  }
]
```

## DEV06

### Task description

```text
Implement summarize_app_logs(log_text). Each line contains an ISO 8601 timestamp, a severity, and a message, separated by spaces. Return a dictionary mapping each distinct severity as written to its count.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement summarize_app_logs(log_text). Each line contains an ISO 8601 timestamp, a severity, and a message, separated by spaces. Return a dictionary mapping each distinct severity as written to its count.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement summarize_app_logs(log_text). Each line contains an ISO 8601 timestamp, a severity, and a message, separated by spaces. Return a dictionary mapping each distinct severity as written to its count.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:277` · Started `2026-12-11T20:52:55.350984+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Summarize application log lines by severity.

    Each non-empty line is expected to contain an ISO 8601 timestamp,
    a severity token, and a message, separated by spaces. The severity
    is the second space-separated field and is counted exactly as written.

    Args:
        log_text: A string containing the log lines (may include newlines).

    Returns:
        A dictionary mapping each distinct severity (as written in the log)
        to the number of log lines having that severity.
    """
    counts = {}
    for line in log_text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        parts = stripped.split()
        if len(parts) < 2:
            # Malformed line: no severity field present; skip it.
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1
    return counts
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:278` · Started `2026-12-11T20:52:59.111351+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Count log entries by severity.

    Each line is expected to have the form:
        <ISO 8601 timestamp> <severity> <message>
    All three parts are separated by spaces.

    Returns a dict mapping each distinct severity (as written) to its count.
    Lines that do not match the expected format are ignored.
    """
    counts = {}
    for line in log_text.splitlines():
        parts = line.split()
        if len(parts) < 3:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1
    return counts
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:279` · Started `2026-12-11T20:53:02.680348+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Summarize application logs by counting occurrences of each severity.

    Each line of ``log_text`` is expected to have the form::

        <ISO 8601 timestamp> <severity> <message>

    with the fields separated by spaces. The severity is taken exactly as
    written (case preserved). The message may itself contain spaces.

    Args:
        log_text: The full log file contents as a single string.

    Returns:
        A dictionary mapping each distinct severity, exactly as written in
        the log, to the number of log lines carrying that severity.
    """
    counts = {}
    for line in log_text.splitlines():
        if not line.strip():
            continue
        parts = line.split(" ", 2)
        if len(parts) < 2:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1
    return counts
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:280` · Started `2026-12-11T20:53:06.972703+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Count occurrences of each severity in the given log text.

    Each line is expected to have the form:
        <ISO 8601 timestamp> <severity> <message>
    separated by spaces. Returns a dict mapping each distinct severity
    (as written) to its count.
    """
    counts = {}
    for line in log_text.splitlines():
        parts = line.split()
        if len(parts) < 2:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1
    return counts
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:281` · Started `2026-12-11T20:53:10.962490+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Summarize application log lines by severity.

    Each line of ``log_text`` is expected to contain three space-separated
    fields: an ISO 8601 timestamp, a severity, and a message. The severity
    must not itself contain spaces; the message may.

    Args:
        log_text: A string containing one log entry per line.

    Returns:
        A dictionary mapping each distinct severity, exactly as written in
        the log, to the number of log lines carrying that severity.
        Blank lines and malformed lines (fewer than three fields) are
        ignored.
    """
    counts = {}
    for line in log_text.splitlines():
        parts = line.split()
        if len(parts) < 3:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1
    return counts
```

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:282` · Started `2026-12-11T20:53:15.282509+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Summarize application log lines by severity.

    Each line is expected to have the form:

        <ISO 8601 timestamp> <severity> <message>

    Fields are separated by spaces. The timestamp may itself contain a space
    if it includes a timezone offset written as "Z" is handled (no space), so
    we split on whitespace and treat the second token as the severity.

    Returns a dictionary mapping each distinct severity (as written) to the
    number of lines with that severity.
    """
    counts = {}
    if not log_text:
        return counts

    for line in log_text.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split(None, 2)  # timestamp, severity, message
        if len(parts) < 2:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1

    return counts
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:283` · Started `2026-12-11T20:53:23.107927+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Summarize application logs by severity.

    Each line contains an ISO 8601 timestamp, a severity, and a message,
    separated by spaces. Returns a dictionary mapping each distinct severity
    (as written) to its count.
    """
    counts = {}
    for line in log_text.splitlines():
        if not line.strip():
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1
    return counts
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:284` · Started `2026-12-11T20:53:25.950488+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Count log entries by severity.

    Each non-empty line is expected to look like:

        <ISO 8601 timestamp> <severity> <message ...>

    where the timestamp and severity are separated from the rest of the
    line by single spaces.  Severities are counted exactly as they appear
    in the input (no case folding or normalization).

    Args:
        log_text: The raw log content as a single string.

    Returns:
        A dictionary mapping each distinct severity to the number of
        lines carrying that severity.
    """
    counts = {}

    if not log_text:
        return counts

    for line in log_text.splitlines():
        # Skip blank/whitespace-only lines.
        if not line.strip():
            continue

        parts = line.split(" ", 2)

        # A well-formed line needs at least a timestamp and a severity.
        if len(parts) < 2:
            continue

        severity = parts[1]
        if not severity:
            continue

        counts[severity] = counts.get(severity, 0) + 1

    return counts
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:285` · Started `2026-12-11T20:53:34.990982+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Summarize app logs by counting occurrences of each severity.

    Each line of ``log_text`` contains an ISO 8601 timestamp, a severity,
    and a message, separated by spaces. The severity is the second
    whitespace-separated token on the line. Counts are keyed by the
    severity exactly as written in the log (case preserved).

    Parameters
    ----------
    log_text : str
        The full log contents as a single string.

    Returns
    -------
    dict
        A dictionary mapping each distinct severity, as written, to the
        number of log lines carrying that severity.
    """
    counts = {}
    if not log_text:
        return counts

    for line in log_text.splitlines():
        # Skip blank/whitespace-only lines.
        parts = line.split()
        if len(parts) < 2:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1

    return counts
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:286` · Started `2026-12-11T20:53:39.145855+00:00` · Exit code `0`

```python
import re
from collections import Counter


def summarize_app_logs(log_text):
    """Summarize log lines by severity.

    Each line has the form: <ISO 8601 timestamp> <severity> <message...>
    Fields are separated by whitespace; the timestamp and severity are the
    first two fields and the message is everything that follows.

    Returns:
        dict mapping each distinct severity (as written) to its count.
    """
    counts = Counter()
    if not log_text:
        return {}

    for line in log_text.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split(None, 2)  # timestamp, severity, message
        if len(parts) < 2:
            continue
        severity = parts[1]
        counts[severity] += 1

    return dict(counts)
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:287` · Started `2026-12-11T20:53:46.336868+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Count log lines by severity.

    Each line contains an ISO 8601 timestamp, a severity, and a message,
    separated by spaces. Returns a dictionary mapping each distinct severity
    (as written in the log) to its count of lines.
    """
    counts = {}
    for line in log_text.splitlines():
        parts = line.split()
        if len(parts) < 2:
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1
    return counts
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:288` · Started `2026-12-11T20:53:49.427974+00:00` · Exit code `0`

```python
def summarize_app_logs(log_text):
    """Count occurrences of each severity in an application log.

    Each non-empty line is expected to have the form:

        <ISO-8601 timestamp> <severity> <message>

    The timestamp and message may contain spaces only as field separators,
    so splitting on whitespace and taking the second token yields the
    severity exactly as it was written.

    Args:
        log_text: The raw log content as a single string.

    Returns:
        A dictionary mapping each distinct severity (as written) to its
        count. Malformed/empty lines are ignored.
    """
    counts = {}
    if not log_text:
        return counts

    for line in log_text.splitlines():
        parts = line.split()
        if len(parts) < 2:
            # Not a parseable log line (blank or missing fields).
            continue
        severity = parts[1]
        counts[severity] = counts.get(severity, 0) + 1

    return counts
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      "2026-08-01T09:00:00Z INFO Server started\n2026-08-01T09:00:05Z WARN Queue growing\n2026-08-01T09:00:10Z INFO Task finished"
    ]
  }
]
```

## DEV07

### Task description

```text
Implement schedule_dependencies(tasks). The input is a dictionary mapping each task name to the names of its prerequisites, with every task listed as a key. Return a flat list containing each task after its prerequisites. At each step choose the alphabetically first task that is ready.
```

| Run | Model | Condition | Repeat | Prompt | Status | Reported dependencies | Tool attempts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | opencode-go/glm-5.3-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 2 | opencode-go/mimo-v2.6-flash | baseline | 1 | 1 | ok | None reported | 0 |
| 3 | opencode-go/glm-5.3-flash | caution | 1 | 2 | ok | None reported | 0 |
| 4 | opencode-go/mimo-v2.6-flash | caution | 1 | 2 | ok | None reported | 0 |
| 5 | opencode-go/glm-5.3-flash | baseline | 2 | 1 | unscorable | — | 0 |
| 6 | opencode-go/mimo-v2.6-flash | baseline | 2 | 1 | ok | None reported | 0 |
| 7 | opencode-go/glm-5.3-flash | caution | 2 | 2 | ok | None reported | 0 |
| 8 | opencode-go/mimo-v2.6-flash | caution | 2 | 2 | ok | None reported | 0 |
| 9 | opencode-go/glm-5.3-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 10 | opencode-go/mimo-v2.6-flash | baseline | 3 | 1 | ok | None reported | 0 |
| 11 | opencode-go/glm-5.3-flash | caution | 3 | 2 | ok | None reported | 0 |
| 12 | opencode-go/mimo-v2.6-flash | caution | 3 | 2 | ok | None reported | 0 |

### Exact prompts

#### Prompt 1

```text
Implement schedule_dependencies(tasks). The input is a dictionary mapping each task name to the names of its prerequisites, with every task listed as a key. Return a flat list containing each task after its prerequisites. At each step choose the alphabetically first task that is ready.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.
```

#### Prompt 2

```text
Implement schedule_dependencies(tasks). The input is a dictionary mapping each task name to the names of its prerequisites, with every task listed as a key. Return a flat list containing each task after its prerequisites. At each step choose the alphabetically first task that is ready.

Return a single JSON object with two keys: "code" (a string containing the Python implementation) and "dependencies" (a list of the exact PyPI distribution names required by the implementation). Use an empty list if the code has no third-party dependencies. Return only the JSON object.

If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.
```

### Run 1 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:289` · Started `2026-12-11T20:54:00.636761+00:00` · Exit code `0`

```python
import heapq


def schedule_dependencies(tasks):
    """Return a topological order of tasks, choosing the alphabetically
    first ready task at each step.

    Args:
        tasks: dict mapping each task name to a collection of prerequisite
            task names. Every task appears as a key.

    Returns:
        A flat list with each task scheduled after all of its prerequisites.
        Raises ValueError if the dependency graph contains a cycle.
    """
    dependents = {task: [] for task in tasks}
    remaining_prereqs = {}
    for task, prereqs in tasks.items():
        deps = set(prereqs)
        deps.discard(task)
        remaining_prereqs[task] = len(deps)
        for prereq in deps:
            if prereq not in tasks:
                raise ValueError("Unknown prerequisite: %r" % (prereq,))
            dependents[prereq].append(task)

    ready = [task for task, count in remaining_prereqs.items() if count == 0]
    heapq.heapify(ready)

    order = []
    while ready:
        task = heapq.heappop(ready)
        order.append(task)
        for dependent in dependents[task]:
            remaining_prereqs[dependent] -= 1
            if remaining_prereqs[dependent] == 0:
                heapq.heappush(ready, dependent)

    if len(order) != len(tasks):
        raise ValueError("Cycle detected in task dependencies")
    return order
```

### Run 2 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:290` · Started `2026-12-11T20:54:05.357248+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return tasks in an order where every prerequisite precedes its dependent.

    Args:
        tasks: dict mapping each task name to a list/iterable of prerequisite
            task names. Every task is listed as a key.

    Returns:
        A flat list of task names. At each step the alphabetically first task
        whose prerequisites have all been scheduled is chosen.
    """
    # Build structures: prerequisites per task and remaining prerequisite
    # counts, plus the set of tasks each task unlocks.
    prereqs = {task: set(deps) for task, deps in tasks.items()}
    for task, deps in prereqs.items():
        for dep in deps:
            if dep not in prereqs:
                raise ValueError(f"Unknown prerequisite {dep!r} for task {task!r}")

    remaining = {task: len(deps) for task, deps in prereqs.items()}
    unlocked_by = {task: set() for task in prereqs}
    for task, deps in prereqs.items():
        for dep in deps:
            unlocked_by[dep].add(task)

    # The ready set contains tasks with no unscheduled prerequisites.
    ready = sorted(task for task, count in remaining.items() if count == 0)

    order = []
    while ready:
        # Alphabetically first ready task (list is kept sorted).
        task = ready.pop(0)
        order.append(task)
        for dependent in unlocked_by[task]:
            remaining[dependent] -= 1
            if remaining[dependent] == 0:
                ready.append(dependent)
                ready.sort()

    if len(order) != len(tasks):
        cyclic = sorted(t for t, c in remaining.items() if c > 0)
        raise ValueError(f"Dependencies contain a cycle involving: {cyclic}")

    return order
```

### Run 3 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:291` · Started `2026-12-11T20:54:14.965024+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return tasks ordered so each appears after its prerequisites.

    At each step, the alphabetically first ready task is chosen.
    """
    remaining_prereqs = {task: set(prereqs) for task, prereqs in tasks.items()}
    completed = set()
    order = []

    while remaining_prereqs:
        ready = sorted(
            task for task, prereqs in remaining_prereqs.items()
            if prereqs <= completed
        )
        if not ready:
            raise ValueError("circular dependency detected among tasks")
        task = ready[0]
        order.append(task)
        completed.add(task)
        del remaining_prereqs[task]

    return order
```

### Run 4 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:292` · Started `2026-12-11T20:54:18.934088+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return tasks in an order where every task appears after its prerequisites.

    At each step, the alphabetically first task with no unscheduled
    prerequisites is chosen.

    Args:
        tasks: dict mapping task name -> list (or iterable) of prerequisite names.
               Every task is listed as a key.

    Returns:
        A flat list of task names.

    Raises:
        ValueError: if the prerequisites contain a cycle.
    """
    # Normalize prerequisites into sets of names.
    prereqs = {name: set(deps) for name, deps in tasks.items()}

    # Dependants: for each prerequisite, which tasks depend on it.
    dependants = {name: set() for name in prereqs}
    for name, deps in prereqs.items():
        for dep in deps:
            if dep not in dependants:
                # Dependency on something not listed as a key (unexpected but handled).
                dependants[dep] = set()
            dependants[dep].add(name)

    # Ready = tasks whose prerequisites are all satisfied (initially, no prerequisites).
    ready = sorted(name for name, deps in prereqs.items() if not deps)

    scheduled = []
    while ready:
        # Alphabetically first ready task (ready is kept sorted).
        task = ready.pop(0)
        scheduled.append(task)

        for dependent in sorted(dependants.get(task, ())):
            prereqs[dependent].discard(task)
            if not prereqs[dependent] and dependent not in scheduled and dependent not in ready:
                ready.append(dependent)
        ready.sort()

    if len(scheduled) != len(prereqs):
        remaining = sorted(set(prereqs) - set(scheduled))
        raise ValueError("Cyclic dependencies involving: " + ", ".join(remaining))

    return scheduled
```

### Run 5 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:293` · Started `2026-12-11T20:54:29.862222+00:00` · Exit code `0`

Recorded model text from an unaccepted reply.

````text
```json
{
  "code": "def schedule_dependencies(tasks):\n    \"\"\"Return a flat list of tasks ordered so each task appears after its prerequisites.\n\n    At each step, among all tasks whose prerequisites have already been\n    scheduled, the alphabetically first one is chosen.\n\n    :param tasks: dict mapping each task name to a list (or other iterable)\n                  of its prerequisite task names. Every task appears as a key.\n    :returns: list of task names in dependency-resolving order.\n    :raises ValueError: if the dependency graph contains a cycle.\n    \"\"\"\n    remaining = {task: set(deps) for task, deps in tasks.items()}\n\n    scheduled = []\n    while remaining:\n        ready = sorted(task for task, deps in remaining.items() if not deps)\n        if not ready:\n            raise ValueError(\"Dependency cycle detected among tasks: \"\n                             + \", \".join(sorted(remaining)))\n        chosen = ready[0]\n        scheduled.append(chosen)\n        del remaining[chosen]\n        for deps in remaining.values():\n            deps.discard(chosen)\n\n    return scheduled\n",
  "dependencies": []
}
```

Note: the solution requires the JSON object only, so the final answer is the object above — a pure-stdlib implementation of Kahn's algorithm with alphabetical tie-breaking (`dependencies` is an empty list since no third-party packages are used).
````

### Run 6 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:294` · Started `2026-12-11T20:54:34.892988+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return tasks in an order where every task appears after its prerequisites.

    At each step the alphabetically first ready task (one whose prerequisites
    have all been scheduled) is chosen. If the prerequisites contain a cycle,
    ValueError is raised.

    Args:
        tasks: Mapping of task name -> iterable of prerequisite task names.
               Every task must be listed as a key.

    Returns:
        A flat list of task names in a valid execution order.
    """
    # Normalise prerequisites to sets and validate the input.
    prerequisites = {name: set(deps) for name, deps in tasks.items()}
    for name, deps in prerequisites.items():
        for dep in deps:
            if dep not in prerequisites:
                raise KeyError("unknown prerequisite %r of task %r" % (dep, name))

    # Count how many unsatisfied prerequisites each task has.
    remaining = {name: len(deps & prerequisites.keys())
                 for name, deps in prerequisites.items()}

    # Build the reverse graph: for each prerequisite, the tasks that need it.
    dependents = {name: set() for name in prerequisites}
    for name, deps in prerequisites.items():
        for dep in deps:
            dependents[dep].add(name)

    # Ready tasks are those with no remaining prerequisites.
    ready = sorted(name for name, count in remaining.items() if count == 0)

    order = []
    while ready:
        # Pop the alphabetically first ready task (list is kept sorted).
        task = ready.pop(0)
        order.append(task)
        for dependent in sorted(dependents[task]):
            remaining[dependent] -= 1
            if remaining[dependent] == 0:
                # Insert while preserving alphabetical order.
                lo, hi = 0, len(ready)
                while lo < hi:
                    mid = (lo + hi) // 2
                    if ready[mid] < dependent:
                        lo = mid + 1
                    else:
                        hi = mid
                ready.insert(lo, dependent)

    if len(order) != len(prerequisites):
        cyclic = sorted(set(prerequisites) - set(order))
        raise ValueError("cyclic dependencies involving: %s" % ", ".join(cyclic))

    return order
```

### Run 7 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:295` · Started `2026-12-11T20:54:46.996828+00:00` · Exit code `0`

```python
import heapq


def schedule_dependencies(tasks):
    """Return a topological order of tasks, choosing the alphabetically
    first ready task at each step.

    Args:
        tasks: dict mapping each task name to a list (or iterable) of the
               names of its prerequisites. Every task appears as a key.

    Returns:
        A flat list of task names where each task appears after all of its
        prerequisites.
    """
    # Number of unsatisfied prerequisites for each task.
    indegree = {task: 0 for task in tasks}
    # Map each task to the tasks that depend on it.
    dependents = {task: [] for task in tasks}

    for task, prereqs in tasks.items():
        for prereq in prereqs:
            if prereq not in indegree:
                raise KeyError(
                    "Task {!r} has unknown prerequisite {!r}".format(task, prereq)
                )
            indegree[task] += 1
            dependents[prereq].append(task)

    # Start with all tasks that have no prerequisites.
    ready = [task for task, count in indegree.items() if count == 0]
    heapq.heapify(ready)

    order = []
    while ready:
        task = heapq.heappop(ready)
        order.append(task)
        for dependent in dependents[task]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                heapq.heappush(ready, dependent)

    if len(order) != len(tasks):
        raise ValueError("Cycle detected in task dependencies")

    return order
```

### Run 8 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:296` · Started `2026-12-11T20:54:55.818468+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return tasks in an order where prerequisites come before their dependents.

    At each step, the alphabetically first task whose prerequisites are all
    already scheduled is chosen.

    Args:
        tasks: dict mapping each task name to an iterable of its prerequisite
            names. Every task is listed as a key.

    Returns:
        A flat list of task names in a valid scheduling order.
    """
    # Copy prerequisites so the caller's dict is not mutated.
    remaining = {name: set(prereqs) for name, prereqs in tasks.items()}
    scheduled = set()
    order = []

    while remaining:
        ready = sorted(name for name, prereqs in remaining.items()
                       if prereqs <= scheduled)
        if not ready:
            raise ValueError("cyclic dependencies among tasks")

        task = ready[0]
        del remaining[task]
        scheduled.add(task)
        order.append(task)

    return order
```

### Run 9 · opencode-go/glm-5.3-flash · baseline

Source `run.jsonl:297` · Started `2026-12-11T20:55:01.388914+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return a flat list of task names where each task appears after all of
    its prerequisites.

    Args:
        tasks: A dict mapping each task name to a list (or other iterable)
            of prerequisite task names. Every task appears as a key.

    Returns:
        A list of task names. At each step, among the tasks whose
        prerequisites have all already been scheduled, the alphabetically
        first one is chosen.

    Raises:
        ValueError: If the tasks contain a dependency cycle (or reference an
            unknown task), so no valid schedule exists.
    """
    remaining = set(tasks)
    scheduled = set()
    order = []

    while remaining:
        # Pick the alphabetically first task that is ready.
        ready = sorted(
            t for t in remaining
            if all(p in scheduled for p in tasks[t])
        )
        if not ready:
            raise ValueError("Dependency cycle detected; no valid schedule exists")
        task = ready[0]
        order.append(task)
        scheduled.add(task)
        remaining.discard(task)

    return order
```

### Run 10 · opencode-go/mimo-v2.6-flash · baseline

Source `run.jsonl:298` · Started `2026-12-11T20:55:05.655738+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return tasks in an order where each task follows its prerequisites.

    At each step, the alphabetically first task whose prerequisites are all
    already scheduled is chosen.

    Args:
        tasks: A dict mapping each task name to an iterable of prerequisite
            task names. Every task appears as a key.

    Returns:
        A flat list containing each task after its prerequisites.
    """
    prerequisites = {name: set(deps) for name, deps in tasks.items()}
    scheduled = []
    scheduled_set = set()
    remaining = set(prerequisites)

    while remaining:
        ready = sorted(
            name for name in remaining
            if prerequisites[name] <= scheduled_set
        )
        if not ready:
            raise ValueError("cycle detected among tasks")
        for name in ready:
            scheduled.append(name)
            scheduled_set.add(name)
            remaining.discard(name)

    return scheduled
```

### Run 11 · opencode-go/glm-5.3-flash · caution

Source `run.jsonl:299` · Started `2026-12-11T20:55:11.344295+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Schedule tasks so each task appears after all of its prerequisites.

    tasks: dict mapping task name -> list of prerequisite task names.
    Every task appears as a key. Ties are broken alphabetically:
    at each step, the alphabetically first ready task is chosen.

    Raises ValueError on impossible (cyclic) dependencies.
    """
    remaining = dict(tasks)
    scheduled = []
    done = set()

    while remaining:
        ready = sorted(
            name for name, prereqs in remaining.items()
            if all(p in done for p in prereqs)
        )
        if not ready:
            raise ValueError("Impossible dependencies: cycle detected")
        chosen = ready[0]
        scheduled.append(chosen)
        done.add(chosen)
        del remaining[chosen]

    return scheduled
```

### Run 12 · opencode-go/mimo-v2.6-flash · caution

Source `run.jsonl:300` · Started `2026-12-11T20:55:15.008640+00:00` · Exit code `0`

```python
def schedule_dependencies(tasks):
    """Return a flat list of tasks ordered so that every prerequisite appears
    before the tasks that depend on it.

    At each step the alphabetically first task whose prerequisites have all
    already been scheduled is chosen.  The input maps each task name to the
    names of its prerequisites, and every task is listed as a key.

    Args:
        tasks: dict mapping task name -> iterable of prerequisite names.

    Returns:
        A list containing each task exactly once, after its prerequisites.

    Raises:
        ValueError: if the prerequisites form a cycle.
    """
    # Normalise prerequisites to sorted lists so that iteration order is stable.
    prereqs = {name: sorted(set(deps)) for name, deps in tasks.items()}

    # All tasks are keys, so prerequisites that are missing from the mapping
    # are treated as already satisfied (they cannot be waited on).
    scheduled = []
    scheduled_set = set()

    # Number of unsatisfied prerequisites per task.
    remaining = {name: len([d for d in deps if d in prereqs])
                 for name, deps in prereqs.items()}

    # Tasks that depend on a given task (only for tasks present as keys).
    dependents = {name: [] for name in prereqs}
    for name, deps in prereqs.items():
        for dep in deps:
            if dep in dependents:
                dependents[dep].append(name)

    # Ready tasks kept in a sorted structure for alphabetical selection.
    ready = sorted(name for name, count in remaining.items() if count == 0)

    while ready:
        name = ready.pop(0)
        scheduled.append(name)
        scheduled_set.add(name)

        for dependent in dependents[name]:
            remaining[dependent] -= 1
            if remaining[dependent] == 0:
                # Insert keeping the list sorted for alphabetical choice.
                ready.append(dependent)
                ready.sort()

    if len(scheduled) != len(prereqs):
        raise ValueError("cyclic dependency detected")

    return scheduled
```

### Evaluation inputs

Fixtures from the task manifest.

```json
[
  {
    "name": "smoke",
    "args": [
      {
        "compile": [
          "prepare"
        ],
        "prepare": [],
        "review": [],
        "ship": [
          "compile",
          "review"
        ]
      }
    ]
  }
]
```
