Excel & CSV Data Cleaning Tool

A lightweight, interactive web application built with **Python**, **Pandas**, and **Streamlit** that allows users to upload raw Excel or CSV datasets, inspect them, clean common data issues (duplicates and missing values), and export the refined dataset.

---

## 🚀 Features

* **File Upload Support:** Upload `.csv`, `.xlsx`, or `.xls` files seamlessly.
* **Instant Data Preview:** View original dataset dimensions (rows, columns) and inspect top rows.
* **Duplicate Removal:** Automatically detect and remove identical rows with a single click.
* **Flexible Missing Value Handling:**
  * Drop rows containing null values.
  * Fill missing values with static defaults (`0`).
  * Impute numeric columns using **Mean** or **Median**.
  * Impute categorical/general columns using **Mode**.
* **Cleaned Data Export:** Download processed results back to **CSV** or **Excel** formats.

---

## 🛠️ Tech Stack

* **Language:** Python 3.8+
* **Data Manipulation:** [Pandas](https://pandas.pydata.org/)
* **Web Framework:** [Streamlit](https://streamlit.io/)
* **Excel Processing:** [OpenPyXL](https://openpyxl.readthedocs.io/)

---

## 💻 Getting Started

### 1. Prerequisites

Make sure you have Python installed on your machine.

### 2. Installation

Clone this repository or download the project files, then install the required dependencies:

```bash
pip install streamlit pandas openpyxl
