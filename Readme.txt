# 📊 Industrial Human Resource Geo-Visualization

## 📌 Project Overview

This project focuses on analyzing and visualizing the distribution of industrial workers across different states in India. The dataset includes state-wise classification of workers across various industries, along with gender-based workforce distribution.

The main objective is to derive meaningful insights from the data and present them through an interactive dashboard.

---

## 🎯 Problem Statement

To analyze the industrial classification of main and marginal workers (excluding agricultural sectors) across different states in India and provide updated insights for better workforce planning and decision-making.

---

## 🛠️ Tools & Technologies Used

* Python
* Pandas
* Plotly
* Streamlit
* NLP (for industry categorization)

---

## 📂 Dataset

The dataset contains state-wise data of industrial workers categorized by:

* Industry type (NIC classification)
* Gender (Male/Female)
* Worker type (Main & Marginal workers)

---

## ⚙️ Project Workflow

### 1️⃣ Data Collection

* Multiple CSV files containing state-wise workforce data were used.

### 2️⃣ Data Preprocessing

* Merged multiple CSV files into a single dataset
* Handled encoding issues (Latin-1)
* Cleaned missing and inconsistent values

### 3️⃣ Feature Engineering

* Created Total_Workers column
* Aggregated gender-based data

### 4️⃣ NLP Categorization

* Applied text processing techniques to group industries into categories like:

  * Manufacturing
  * Retail
  * Construction
  * Transport
  * Healthcare
  * Others

### 5️⃣ Exploratory Data Analysis (EDA)

* State-wise workforce distribution
* Industry-wise analysis
* Gender comparison

### 6️⃣ Visualization

* Created interactive charts using Plotly

### 7️⃣ Dashboard Development

* Built an interactive dashboard using Streamlit
* Added filters and dynamic visualizations

---

## 📊 Key Insights

* Manufacturing sector employs the highest number of workers
* Retail and trade sectors contribute significantly
* Female participation varies across industries
* Workforce distribution differs across states

---

## 🖥️ How to Run the Project

1. Clone the repository:

```
git clone <your-repo-link>
```

2. Navigate to the project folder:

```
cd project-folder
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run the Streamlit app:

```
streamlit run app.py
```

---

## 📁 Project Structure

```
project/
│── app.py
│── final_data.csv
│── README.md
```

---

## 🚀 Future Improvements

* Add more advanced NLP techniques
* Improve UI/UX of dashboard
* Integrate real-time data

---

## 👨‍💻 Author

* Sandeep Kumar Sen

---

## ⭐ Acknowledgement

This project is based on industrial workforce classification data and aims to support better decision-making through data visualization.
