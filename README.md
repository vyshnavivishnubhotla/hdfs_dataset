HDFS Log Analysis and Anomaly Detection

Project Overview

This project analyzes Hadoop Distributed File System (HDFS) logs to identify unusual log patterns and detect anomalies using Python.

The project explores structured HDFS log data, combines log records with anomaly labels, and visualizes the distribution of normal and anomalous records.

Dataset

The project uses the following datasets:

* HDFS_100k.log_structured.csv – Structured HDFS log records.
* HDFS.anomaly_label.csv – Anomaly labels associated with HDFS block IDs.

Tools and Technologies

* Python
* Pandas
* NumPy
* Matplotlib
* Jupyter Notebook

Project Workflow

1. Load the structured HDFS log dataset.
2. Load the anomaly label dataset.
3. Merge both datasets using the BlockId column.
4. Analyze normal and anomalous log records.
5. Visualize anomaly counts and distributions.
6. Generate graphs to understand the results.

Results

The analysis produced the following results:

Category	Number of Records
Total log records	104,815
Normal records	101,544
Anomaly records	3,271

Visualizations

The project includes visualizations such as:

* HDFS anomaly distribution graph
* Anomaly counts
* Anomaly distribution by component

Screenshots of the project workflow and results are available in the screenshots folder.

Project Structure

hdfs_dataset/
│
├── screenshots/
├── HDFS_100k.log_structured.csv
├── HDFS.anomaly_label.csv
├── HDFS_Log_Analysis_Rebuilt.ipynb
├── anomalies_by_component.png
├── hdfs_anomaly_distribution.png
└── README.md

How to Run

1. Clone or download this repository.
2. Open the project in Jupyter Notebook or Antigravity IDE.
3. Install the required Python libraries:

pip install pandas numpy matplotlib

4. Open HDFS_Log_Analysis_Rebuilt.ipynb.
5. Run the notebook cells in sequence.

Conclusion

This project demonstrates how Python-based log analysis can help explore large-scale HDFS logs, identify anomalous records, and visualize patterns that may help with understanding distributed system behaviour.

Project Focus: HDFS Log Analysis | Anomaly Detection | Python | Data Visualization.





Machine Learning - Anomaly Detection

The project uses the Isolation Forest algorithm to identify anomalous HDFS blocks.

Model Workflow

1. Extract Block IDs from HDFS log records.
2. Aggregate log records into block-level features.
3. Prepare numerical features for machine learning.
4. Split the dataset into 80% training and 20% testing data.
5. Train the Isolation Forest model.
6. Generate normal and anomaly predictions.
7. Evaluate the model using a confusion matrix and classification report.

Model Evaluation Results

The Isolation Forest model was evaluated using a separate test dataset containing 1,588 HDFS blocks.

Metric	Result
Accuracy	80.86%
Normal Precision	98%
Normal Recall	82%
Anomaly Precision	11%
Anomaly Recall	56%
Anomaly F1-score	19%

Confusion Matrix Results

Metric	Count
True Negative (TN)	1,249
False Positive (FP)	276
False Negative (FN)	28
True Positive (TP)	35

Confusion Matrix Visualization

Conclusion

The Isolation Forest model was successfully trained and evaluated on HDFS log data to identify anomalous blocks.

The model achieved 80.86% accuracy on the test dataset and successfully detected 35 out of 63 actual anomalies.

The evaluation also revealed opportunities for improvement, particularly in reducing false positives and improving anomaly detection precision.

This project demonstrates how machine learning techniques can be applied to log analysis and anomaly detection in distributed systems.