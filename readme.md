# SpaceX Falcon 9 First Stage Landing Prediction

## Project Overview 🚀
This project focuses on **predicting the successful landing of SpaceX's Falcon 9 first stage** using machine learning techniques. The ability to reuse the first stage is the primary driver behind SpaceX's significantly lower launch costs ($62 million) compared to competitors (upward of $165 million). By predicting landing success, this project helps estimate the reliability and cost-effectiveness of future launches.

---

## Key Findings 🎯
1. **Model Performance:** All major Machine Learning models (Logistic Regression, SVM, and Decision Trees) achieved a high and consistent **~83.33% accuracy** in predicting landing success on the test set.
2. **Influential Factors:** Key factors identified as strongly influencing the landing success outcome are:
    * **Payload Mass**
    * **Launch Site**
    * **Booster Version**
    * **Orbit Type**
3. **Temporal Trend:** There is a **clear, measurable improvement in launch success rates over time**, reflecting SpaceX's increased proficiency and technological advancements.

---

## Repository Structure 📂

| File/Folder | Description |
| :--- | :--- |
| `Dashboard/` | Contains files for the interactive Plotly Dash application. |
| ├── `spacex_dash_app.py` | Python script for the interactive dashboard. |
| ├── `spacex_launch_geo.csv` | Geographic launch data used by the dashboard. |
| `jupyter-labs-eda-dataviz-v2.ipynb` | **Exploratory Data Analysis (EDA)** and visualization. |
| `jupyter-labs-eda-sql-coursera_sqllite.ipynb` | Data wrangling and cleaning using **SQL**. |
| `lab-jupyter-launch-site-location-v2.ipynb` | **Interactive Visual Analytics** using Folium maps. |
| `SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb` | **Predictive Analysis** and Machine Learning model implementation. |
| `spacex_launch_geo.csv` | Primary dataset used throughout the project. |
| `ds-capstone-presentation.pdf` | Project presentation slides (Capstone). |

---

## Project Components & Analysis

### 1. Data Collection and Wrangling
The project utilizes a dataset containing comprehensive information on Falcon 9 launches, including launch details, booster specifications, payload information, and the crucial landing outcome (`Class` feature). The data was cleaned and preprocessed (including SQL-based manipulation) to prepare it for subsequent analysis.

### 2. Exploratory Data Analysis (EDA)
**Notebook:** `jupyter-labs-eda-dataviz-v2.ipynb`
* Visualization of launch trends and patterns.
* In-depth analysis of overall launch success rates.
* Investigation of the relationship between **payload mass** and success.
* Comparative performance analysis of each **launch site**.

### 3. Interactive Visual Analytics (Geo-Spatial)
**Notebook:** `lab-jupyter-launch-site-location-v2.ipynb`
* Creation of interactive Folium maps to visualize launch sites globally.
* Geographical analysis of successful vs. failed landing locations.
* Proximity analysis to key infrastructure (e.g., ports, control centers).

### 4. Predictive Analysis (Machine Learning)
**Notebook:** `SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb`
Machine Learning models were implemented, trained, and evaluated:
| Model | Accuracy |
| :--- | :--- |
| **Logistic Regression** | 83.33% |
| **Support Vector Machines (SVM)** | 83.33% |
| **Decision Trees** | 83.33% |
| **K-Nearest Neighbors (KNN)** | 77.78% |

### 5. Dashboard
**File:** `Dashboard/spacex_dash_app.py`
* An interactive **Plotly Dash** application designed for real-time visualization.
* Allows users to filter data and analyze success rates based on launch site and other parameters.

---

## Technologies Used 🛠️
* **Python**
* **Pandas** (Data manipulation)
* **Scikit-learn** (Machine Learning)
* **Matplotlib/Seaborn** (Static Visualization)
* **Folium** (Geospatial Visualization)
* **Plotly Dash** (Interactive Dashboard)
* **SQL** (Data Wrangling/Cleaning)
* **Jupyter Notebooks** (Development Environment)
* **NumPy**

---

## Installation and Usage 💻

1.  **Clone the repository:**
    ```bash
    git clone <repository-link-here>
    cd <repository-name>
    ```

2.  **Install required packages:**
    ```bash
    pip install numpy pandas seaborn scikit-learn folium plotly dash
    ```

3.  **Run Jupyter notebooks:**
    * Start by running the EDA notebooks (`jupyter-labs-eda-*`) and the interactive map notebook (`lab-jupyter-launch-site-location-v2.ipynb`).
    * Proceed to the machine learning model building notebook (`SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb`).

4.  **Launch the Dashboard:**
    ```bash
    python Dashboard/spacex_dash_app.py
    ```

---

## Authors
* **Original Notebooks:** Developed by the IBM Data Science Course team.
* **Modifications and Analysis:** Performed by course participants.

---

## License
© IBM Corporation 2022. All rights reserved.