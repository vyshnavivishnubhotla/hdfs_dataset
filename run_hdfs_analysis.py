import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
print("HDFS Log Analysis Started!")

# Load HDFS datasets
logs = pd.read_csv("HDFS_100k.log_structured.csv")
labels = pd.read_csv("HDFS.anomaly_label.csv")

# Extract Block IDs
logs["BlockId"] = logs["Content"].str.extract(r"(blk_-?\d+)")
logs = logs.merge(labels, on="BlockId", how="left")
block_features = logs.groupby("BlockId").agg(
    total_events=("EventId", "count"),
    unique_events=("EventId", "nunique"),
    unique_components=("Component", "nunique"),
    Label=("Label", "first")
).reset_index()

print("Block-level features created!")
print("Total blocks:", len(block_features))
features = block_features[
    ["total_events", "unique_events", "unique_components"]
]
actual_labels = block_features["Label"].map(
    {"Normal": 0, "Anomaly": 1}
)
X_train, X_test, y_train, y_test = train_test_split(
    features,
    actual_labels,
    test_size=0.2,
    random_state=42,
    stratify=actual_labels
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
model = IsolationForest(
    n_estimators=100,
    contamination="auto",
    random_state=42
)

model.fit(X_train)

print("Isolation Forest model trained successfully!")
predictions = model.predict(X_test)

predicted_labels = pd.Series(
    predictions,
    index=y_test.index
).map({
    1: "Normal",
    -1: "Anomaly"
})

actual_labels_test = y_test.map({
    0: "Normal",
    1: "Anomaly"
})

print("Anomaly predictions generated successfully!")
print(predicted_labels.value_counts())
print("\nModel Evaluation Results")

print("Accuracy:", round(
    accuracy_score(actual_labels_test, predicted_labels), 4
))

print("\nClassification Report:")
print(classification_report(
    actual_labels_test,
    predicted_labels,
    labels=["Normal", "Anomaly"],
    zero_division=0
))
cm = confusion_matrix(
    actual_labels_test,
    predicted_labels,
    labels=["Normal", "Anomaly"]
)

tn, fp, fn, tp = cm.ravel()

print("\nConfusion Matrix Results")
print("True Negative (TN):", tn)
print("False Positive (FP):", fp)
print("False Negative (FN):", fn)
print("True Positive (TP):", tp)
plt.figure(figsize=(8, 6))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Normal", "Anomaly"],
    yticklabels=["Normal", "Anomaly"]
)

plt.title("Isolation Forest - Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.tight_layout()

plt.savefig(
    "isolation_forest_confusion_matrix.png",
    dpi=300
)

plt.close()

print("Confusion matrix saved successfully!")
print("HDFS AIOps Analysis Completed!")
print("HDFS Log Analysis Started!")

# Load HDFS datasets
logs = pd.read_csv("HDFS_100k.log_structured.csv")
labels = pd.read_csv("HDFS.anomaly_label.csv")

# Extract Block IDs
logs["BlockId"] = logs["Content"].str.extract(r"(blk_-?\d+)")

# Merge logs with actual labels
logs = logs.merge(labels, on="BlockId", how="left")

# Display results
print("Total log records:", len(logs))
print("\nAnomaly distribution:")
print(logs["Label"].value_counts())

print("\nHDFS Log Analysis Completed!")
