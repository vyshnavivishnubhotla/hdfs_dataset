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