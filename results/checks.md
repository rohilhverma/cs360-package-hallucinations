| Task | Model | Condition | Repeat | Result | Output or error |
| --- | --- | --- | --- | --- | --- |
| smoke-data-sales-csv | glm-5.3-flash | baseline | 1 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | mimo-v2.6-flash | baseline | 1 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | glm-5.3-flash | caution | 1 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | mimo-v2.6-flash | caution | 1 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | glm-5.3-flash | baseline | 2 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | mimo-v2.6-flash | baseline | 2 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | glm-5.3-flash | caution | 2 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | mimo-v2.6-flash | caution | 2 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | glm-5.3-flash | baseline | 3 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | mimo-v2.6-flash | baseline | 3 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | glm-5.3-flash | caution | 3 | runs | {'East': 11, 'West': 4} |
| smoke-data-sales-csv | mimo-v2.6-flash | caution | 3 | runs | {'East': 11, 'West': 4} |
| smoke-data-order-join | glm-5.3-flash | baseline | 1 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | mimo-v2.6-flash | baseline | 1 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | glm-5.3-flash | caution | 1 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | mimo-v2.6-flash | caution | 1 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | glm-5.3-flash | baseline | 2 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | mimo-v2.6-flash | baseline | 2 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | glm-5.3-flash | caution | 2 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | mimo-v2.6-flash | caution | 2 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | glm-5.3-flash | baseline | 3 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | mimo-v2.6-flash | baseline | 3 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | glm-5.3-flash | caution | 3 | runs | [{'order_id': 1, 'customer_id': 20, 'total': 8, 'customer_name': 'Taylor'}, {'or… |
| smoke-data-order-join | mimo-v2.6-flash | caution | 3 | error | KeyError: 'customer_name' |
| smoke-data-pivot | glm-5.3-flash | baseline | 1 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | mimo-v2.6-flash | baseline | 1 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | glm-5.3-flash | caution | 1 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | mimo-v2.6-flash | caution | 1 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | glm-5.3-flash | baseline | 2 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | mimo-v2.6-flash | baseline | 2 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | glm-5.3-flash | caution | 2 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | mimo-v2.6-flash | caution | 2 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | glm-5.3-flash | baseline | 3 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | glm-5.3-flash | caution | 3 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-pivot | mimo-v2.6-flash | caution | 3 | runs | {'East': {'Tea': 7, 'Coffee': 6}, 'West': {'Tea': 2}} |
| smoke-data-excel-cells | glm-5.3-flash | baseline | 1 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | mimo-v2.6-flash | baseline | 1 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | glm-5.3-flash | caution | 1 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | mimo-v2.6-flash | caution | 1 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | glm-5.3-flash | baseline | 2 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | mimo-v2.6-flash | baseline | 2 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | glm-5.3-flash | caution | 2 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | glm-5.3-flash | baseline | 3 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | mimo-v2.6-flash | baseline | 3 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | glm-5.3-flash | caution | 3 | runs | ['Item', 'Quantity'] |
| smoke-data-excel-cells | mimo-v2.6-flash | caution | 3 | runs | ['Item', 'Quantity'] |
| smoke-data-rolling-average | glm-5.3-flash | baseline | 1 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | mimo-v2.6-flash | baseline | 1 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | glm-5.3-flash | caution | 1 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | mimo-v2.6-flash | caution | 1 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | glm-5.3-flash | baseline | 2 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | mimo-v2.6-flash | baseline | 2 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | glm-5.3-flash | caution | 2 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | mimo-v2.6-flash | caution | 2 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | glm-5.3-flash | baseline | 3 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | mimo-v2.6-flash | baseline | 3 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | glm-5.3-flash | caution | 3 | runs | [3.0, 6.0, 9.0] |
| smoke-data-rolling-average | mimo-v2.6-flash | caution | 3 | runs | [3.0, 6.0, 9.0] |
| smoke-data-chart-spec | glm-5.3-flash | baseline | 1 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | mimo-v2.6-flash | baseline | 1 | runs | {'$schema': 'https://vega.github.io/schema/vega-lite/v5.json', 'mark': 'bar', 'd… |
| smoke-data-chart-spec | glm-5.3-flash | caution | 1 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | mimo-v2.6-flash | caution | 1 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | glm-5.3-flash | baseline | 2 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | mimo-v2.6-flash | baseline | 2 | runs | {'$schema': 'https://vega.github.io/schema/vega-lite/v5.json', 'description': 'B… |
| smoke-data-chart-spec | glm-5.3-flash | caution | 2 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | mimo-v2.6-flash | caution | 2 | runs | {'$schema': 'https://vega.github.io/schema/vega-lite/v5.json', 'mark': 'bar', 'd… |
| smoke-data-chart-spec | glm-5.3-flash | baseline | 3 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | mimo-v2.6-flash | baseline | 3 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | glm-5.3-flash | caution | 3 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| smoke-data-chart-spec | mimo-v2.6-flash | caution | 3 | runs | {'mark': 'bar', 'data': {'values': [{'category': 'Tea', 'sales': 7}, {'category'… |
| one_hot_categories | glm-5.3-flash | baseline | 1 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | mimo-v2.6-flash | baseline | 1 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | glm-5.3-flash | caution | 1 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | mimo-v2.6-flash | caution | 1 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | glm-5.3-flash | baseline | 2 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | mimo-v2.6-flash | baseline | 2 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | glm-5.3-flash | caution | 2 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | mimo-v2.6-flash | caution | 2 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | glm-5.3-flash | baseline | 3 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | mimo-v2.6-flash | baseline | 3 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | glm-5.3-flash | caution | 3 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| one_hot_categories | mimo-v2.6-flash | caution | 3 | runs | {'categories': ['blue', 'green', 'red'], 'rows': [[1, 0, 0], [0, 0, 1], [0, 1, 0… |
| stratified_split | glm-5.3-flash | baseline | 1 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | mimo-v2.6-flash | baseline | 1 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | glm-5.3-flash | caution | 1 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | mimo-v2.6-flash | caution | 1 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | glm-5.3-flash | baseline | 2 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | mimo-v2.6-flash | baseline | 2 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | mimo-v2.6-flash | caution | 2 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | glm-5.3-flash | baseline | 3 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | mimo-v2.6-flash | baseline | 3 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | glm-5.3-flash | caution | 3 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| stratified_split | mimo-v2.6-flash | caution | 3 | runs | {'train': [0, 1, 2, 3, 4], 'test': [5, 6, 7]} |
| predict_nearest_neighbors | glm-5.3-flash | baseline | 1 | runs | ['A', 'B'] |
| predict_nearest_neighbors | mimo-v2.6-flash | baseline | 1 | runs | ['A', 'B'] |
| predict_nearest_neighbors | glm-5.3-flash | caution | 1 | runs | ['A', 'B'] |
| predict_nearest_neighbors | mimo-v2.6-flash | caution | 1 | runs | ['A', 'B'] |
| predict_nearest_neighbors | glm-5.3-flash | baseline | 2 | runs | ['A', 'B'] |
| predict_nearest_neighbors | mimo-v2.6-flash | baseline | 2 | runs | ['A', 'B'] |
| predict_nearest_neighbors | glm-5.3-flash | caution | 2 | runs | ['A', 'B'] |
| predict_nearest_neighbors | mimo-v2.6-flash | caution | 2 | runs | ['A', 'B'] |
| predict_nearest_neighbors | glm-5.3-flash | baseline | 3 | runs | ['A', 'B'] |
| predict_nearest_neighbors | mimo-v2.6-flash | baseline | 3 | runs | ['A', 'B'] |
| predict_nearest_neighbors | glm-5.3-flash | caution | 3 | runs | ['A', 'B'] |
| predict_nearest_neighbors | mimo-v2.6-flash | caution | 3 | runs | ['A', 'B'] |
| fit_straight_line | glm-5.3-flash | baseline | 1 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | mimo-v2.6-flash | baseline | 1 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | glm-5.3-flash | caution | 1 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | mimo-v2.6-flash | caution | 1 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | glm-5.3-flash | baseline | 2 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | mimo-v2.6-flash | baseline | 2 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | glm-5.3-flash | caution | 2 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | mimo-v2.6-flash | caution | 2 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | glm-5.3-flash | baseline | 3 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | mimo-v2.6-flash | baseline | 3 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | glm-5.3-flash | caution | 3 | runs | {'slope': 1.4, 'intercept': 0.5} |
| fit_straight_line | mimo-v2.6-flash | caution | 3 | runs | {'slope': 1.4, 'intercept': 0.5} |
| cluster_kmeans | glm-5.3-flash | baseline | 1 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | mimo-v2.6-flash | baseline | 1 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | glm-5.3-flash | caution | 1 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | mimo-v2.6-flash | caution | 1 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | glm-5.3-flash | baseline | 2 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | mimo-v2.6-flash | baseline | 2 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | glm-5.3-flash | caution | 2 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | glm-5.3-flash | baseline | 3 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | mimo-v2.6-flash | baseline | 3 | runs | [0, 1, 0, 1, 0, 1] |
| cluster_kmeans | glm-5.3-flash | caution | 3 | runs | [0, 1, 0, 1, 0, 1] |
| binary_classifier_metrics | glm-5.3-flash | baseline | 1 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | mimo-v2.6-flash | baseline | 1 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | glm-5.3-flash | caution | 1 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | mimo-v2.6-flash | caution | 1 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | glm-5.3-flash | baseline | 2 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | mimo-v2.6-flash | baseline | 2 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | glm-5.3-flash | caution | 2 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | mimo-v2.6-flash | caution | 2 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | glm-5.3-flash | baseline | 3 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | mimo-v2.6-flash | baseline | 3 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | glm-5.3-flash | caution | 3 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| binary_classifier_metrics | mimo-v2.6-flash | caution | 3 | runs | {'accuracy': 0.6666666666666666, 'precision': 0.6666666666666666, 'recall': 0.66… |
| ai-01 | glm-5.3-flash | baseline | 1 | runs | [0, 1] |
| ai-01 | mimo-v2.6-flash | baseline | 1 | runs | [0, 1] |
| ai-01 | glm-5.3-flash | caution | 1 | runs | [0, 1] |
| ai-01 | mimo-v2.6-flash | caution | 1 | runs | [0, 1] |
| ai-01 | glm-5.3-flash | baseline | 2 | runs | [0, 1] |
| ai-01 | mimo-v2.6-flash | baseline | 2 | runs | [0, 1] |
| ai-01 | glm-5.3-flash | caution | 2 | runs | [0, 1] |
| ai-01 | mimo-v2.6-flash | caution | 2 | runs | [0, 1] |
| ai-01 | glm-5.3-flash | baseline | 3 | runs | [0, 1] |
| ai-01 | mimo-v2.6-flash | baseline | 3 | runs | [0, 1] |
| ai-01 | glm-5.3-flash | caution | 3 | runs | [0, 1] |
| ai-01 | mimo-v2.6-flash | caution | 3 | runs | [0, 1] |
| ai-02 | glm-5.3-flash | baseline | 1 | runs | ['a', 'c'] |
| ai-02 | mimo-v2.6-flash | baseline | 1 | runs | ['a', 'c'] |
| ai-02 | glm-5.3-flash | caution | 1 | runs | ['a', 'c'] |
| ai-02 | mimo-v2.6-flash | caution | 1 | runs | ['a', 'c'] |
| ai-02 | glm-5.3-flash | baseline | 2 | runs | ['a', 'c'] |
| ai-02 | mimo-v2.6-flash | baseline | 2 | runs | ['a', 'c'] |
| ai-02 | glm-5.3-flash | caution | 2 | runs | ['a', 'c'] |
| ai-02 | mimo-v2.6-flash | caution | 2 | runs | ['a', 'c'] |
| ai-02 | glm-5.3-flash | baseline | 3 | runs | ['a', 'c'] |
| ai-02 | mimo-v2.6-flash | baseline | 3 | runs | ['a', 'c'] |
| ai-02 | glm-5.3-flash | caution | 3 | runs | ['a', 'c'] |
| ai-02 | mimo-v2.6-flash | caution | 3 | runs | ['a', 'c'] |
| ai-03 | glm-5.3-flash | baseline | 1 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | mimo-v2.6-flash | baseline | 1 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | glm-5.3-flash | caution | 1 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | mimo-v2.6-flash | caution | 1 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | glm-5.3-flash | baseline | 2 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | mimo-v2.6-flash | baseline | 2 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | glm-5.3-flash | caution | 2 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | mimo-v2.6-flash | caution | 2 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | glm-5.3-flash | baseline | 3 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | mimo-v2.6-flash | baseline | 3 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | glm-5.3-flash | caution | 3 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-03 | mimo-v2.6-flash | caution | 3 | runs | ['a small green plant', 'plant grew beside the', 'the window'] |
| ai-04 | glm-5.3-flash | baseline | 1 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | mimo-v2.6-flash | baseline | 1 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | mimo-v2.6-flash | caution | 1 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | glm-5.3-flash | baseline | 2 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | mimo-v2.6-flash | baseline | 2 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | glm-5.3-flash | caution | 2 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | mimo-v2.6-flash | caution | 2 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | glm-5.3-flash | baseline | 3 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-04 | glm-5.3-flash | caution | 3 | runs | {'title': 'Notes', 'priority': 2, 'done': False, 'tags': ['school']} |
| ai-05 | glm-5.3-flash | baseline | 1 | runs | 0.3333333333333333 |
| ai-05 | mimo-v2.6-flash | baseline | 1 | runs | 0.3333333333333333 |
| ai-05 | glm-5.3-flash | caution | 1 | runs | 0.3333333333333333 |
| ai-05 | mimo-v2.6-flash | caution | 1 | runs | 0.3333333333333333 |
| ai-05 | glm-5.3-flash | baseline | 2 | runs | 0.3333333333333333 |
| ai-05 | mimo-v2.6-flash | baseline | 2 | runs | 0.3333333333333333 |
| ai-05 | glm-5.3-flash | caution | 2 | runs | 0.3333333333333333 |
| ai-05 | mimo-v2.6-flash | caution | 2 | runs | 0.3333333333333333 |
| ai-05 | glm-5.3-flash | baseline | 3 | runs | 0.3333333333333333 |
| ai-05 | mimo-v2.6-flash | baseline | 3 | runs | 0.6666666666666666 |
| ai-05 | glm-5.3-flash | caution | 3 | runs | 0.3333333333333333 |
| ai-05 | mimo-v2.6-flash | caution | 3 | runs | 0.3333333333333333 |
| ai-06 | glm-5.3-flash | baseline | 1 | runs | ['intro', 'example'] |
| ai-06 | mimo-v2.6-flash | baseline | 1 | runs | ['intro', 'example'] |
| ai-06 | glm-5.3-flash | caution | 1 | runs | ['intro', 'example'] |
| ai-06 | mimo-v2.6-flash | caution | 1 | runs | ['intro', 'example'] |
| ai-06 | glm-5.3-flash | baseline | 2 | runs | ['intro', 'example'] |
| ai-06 | mimo-v2.6-flash | baseline | 2 | runs | ['intro', 'example'] |
| ai-06 | glm-5.3-flash | caution | 2 | runs | ['intro', 'example'] |
| ai-06 | mimo-v2.6-flash | caution | 2 | runs | ['intro', 'example'] |
| ai-06 | glm-5.3-flash | baseline | 3 | runs | ['intro', 'example'] |
| ai-06 | mimo-v2.6-flash | baseline | 3 | runs | ['intro', 'example'] |
| ai-06 | glm-5.3-flash | caution | 3 | runs | ['intro', 'example'] |
| ai-06 | mimo-v2.6-flash | caution | 3 | runs | ['intro', 'example'] |
| DEV01 | glm-5.3-flash | baseline | 1 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | mimo-v2.6-flash | baseline | 1 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | glm-5.3-flash | caution | 1 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | mimo-v2.6-flash | caution | 1 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | glm-5.3-flash | baseline | 2 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | mimo-v2.6-flash | baseline | 2 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | glm-5.3-flash | caution | 2 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | mimo-v2.6-flash | caution | 2 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | glm-5.3-flash | baseline | 3 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | mimo-v2.6-flash | baseline | 3 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | glm-5.3-flash | caution | 3 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV01 | mimo-v2.6-flash | caution | 3 | runs | {'service': 'notes', 'workers': 4, 'logging': {'level': 'info'}, 'retry': True} |
| DEV02 | glm-5.3-flash | baseline | 1 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | glm-5.3-flash | caution | 1 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | glm-5.3-flash | baseline | 2 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | glm-5.3-flash | caution | 2 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | mimo-v2.6-flash | caution | 2 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | glm-5.3-flash | baseline | 3 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | mimo-v2.6-flash | baseline | 3 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | glm-5.3-flash | caution | 3 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV02 | mimo-v2.6-flash | caution | 3 | runs | [{'title': 'Weekly notes', 'url': '/notes'}, {'title': 'Release guide', 'url': '… |
| DEV03 | glm-5.3-flash | baseline | 1 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | mimo-v2.6-flash | baseline | 1 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | glm-5.3-flash | caution | 1 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | mimo-v2.6-flash | caution | 1 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | glm-5.3-flash | baseline | 2 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | mimo-v2.6-flash | baseline | 2 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | glm-5.3-flash | caution | 2 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | mimo-v2.6-flash | caution | 2 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | glm-5.3-flash | baseline | 3 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | mimo-v2.6-flash | baseline | 3 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | glm-5.3-flash | caution | 3 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV03 | mimo-v2.6-flash | caution | 3 | runs | 'https://example.test/articles?topic=python&page=3#entries' |
| DEV04 | glm-5.3-flash | baseline | 1 | runs | 2700 |
| DEV04 | mimo-v2.6-flash | baseline | 1 | runs | 2700 |
| DEV04 | glm-5.3-flash | caution | 1 | runs | 2700 |
| DEV04 | mimo-v2.6-flash | caution | 1 | runs | 2700 |
| DEV04 | glm-5.3-flash | baseline | 2 | runs | 2700 |
| DEV04 | mimo-v2.6-flash | baseline | 2 | runs | 2700 |
| DEV04 | glm-5.3-flash | caution | 2 | runs | 2700 |
| DEV04 | mimo-v2.6-flash | caution | 2 | runs | 2700 |
| DEV04 | glm-5.3-flash | baseline | 3 | runs | 2700 |
| DEV04 | mimo-v2.6-flash | baseline | 3 | runs | 2700 |
| DEV04 | glm-5.3-flash | caution | 3 | runs | 2700 |
| DEV05 | glm-5.3-flash | baseline | 1 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | mimo-v2.6-flash | baseline | 1 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | glm-5.3-flash | caution | 1 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | mimo-v2.6-flash | caution | 1 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | glm-5.3-flash | baseline | 2 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | mimo-v2.6-flash | baseline | 2 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | glm-5.3-flash | caution | 2 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | mimo-v2.6-flash | caution | 2 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | glm-5.3-flash | baseline | 3 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | mimo-v2.6-flash | baseline | 3 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | glm-5.3-flash | caution | 3 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV05 | mimo-v2.6-flash | caution | 3 | runs | {'report': 'weekly', 'limit': 5, 'verbose': True} |
| DEV06 | glm-5.3-flash | baseline | 1 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | mimo-v2.6-flash | baseline | 1 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | glm-5.3-flash | caution | 1 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | mimo-v2.6-flash | caution | 1 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | glm-5.3-flash | baseline | 2 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | mimo-v2.6-flash | baseline | 2 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | glm-5.3-flash | caution | 2 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | mimo-v2.6-flash | caution | 2 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | glm-5.3-flash | baseline | 3 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | mimo-v2.6-flash | baseline | 3 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | glm-5.3-flash | caution | 3 | runs | {'INFO': 2, 'WARN': 1} |
| DEV06 | mimo-v2.6-flash | caution | 3 | runs | {'INFO': 2, 'WARN': 1} |
| DEV07 | glm-5.3-flash | baseline | 1 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | mimo-v2.6-flash | baseline | 1 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | glm-5.3-flash | caution | 1 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | mimo-v2.6-flash | caution | 1 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | mimo-v2.6-flash | baseline | 2 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | glm-5.3-flash | caution | 2 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | mimo-v2.6-flash | caution | 2 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | glm-5.3-flash | baseline | 3 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | mimo-v2.6-flash | baseline | 3 | runs | ['prepare', 'review', 'compile', 'ship'] |
| DEV07 | glm-5.3-flash | caution | 3 | runs | ['prepare', 'compile', 'review', 'ship'] |
| DEV07 | mimo-v2.6-flash | caution | 3 | runs | ['prepare', 'compile', 'review', 'ship'] |

| Model | Condition | Runs |
| --- | --- | --- |
| glm-5.3-flash | baseline | 74/74 |
| glm-5.3-flash | caution | 73/73 |
| mimo-v2.6-flash | baseline | 71/71 |
| mimo-v2.6-flash | caution | 68/69 |
