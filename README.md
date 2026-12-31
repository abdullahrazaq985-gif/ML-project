URL Classification System Using Machine Learning
1. Project Overview
The URL Classification System is a Machine Learning project that automatically classifies website URLs into predefined categories. It uses Supervised Machine Learning to analyze URL text and predict the category to which a URL belongs.
The system uses CountVectorizer for feature extraction and Logistic Regression for classification. A trained model is saved using Joblib and loaded by a separate Python program to make predictions.
2. Problem Statement
The internet contains a large number of websites belonging to different categories. Manually identifying and organizing these websites can be time-consuming.
This project aims to automate URL categorization by developing a Machine Learning model that can predict the category of a website based on its URL.
3. Project Objectives
Develop a URL classification system using Machine Learning.
Train a model using a labelled URL dataset.
Classify URLs into predefined categories.
Evaluate the model's performance.
Save and reuse the trained model.
Provide an interactive program for URL classification.
4. Technologies and Tools
Tool / Library	Purpose
Python	Main programming language
Pandas	Dataset handling
Scikit-learn	Machine Learning algorithms
CountVectorizer	Text feature extraction
Logistic Regression	URL classification
Joblib	Saving and loading the trained model
Google Colab / Jupyter Notebook	Model development and training
5. Dataset
The project uses a labelled CSV dataset containing two main columns:
URL: The website address provided as input.
Category: The predefined category assigned to that URL.
The model is trained to recognize patterns in URLs and associate them with their corresponding categories.
Classification Categories
The system supports the following nine categories:
Banking and Finance
E-commerce
Educational
Entertainment
Government
News and Media
Other
Social Media
Technology
6. Machine Learning Algorithm
The project uses Logistic Regression, a supervised Machine Learning algorithm, to perform multiclass classification.
Feature Extraction: CountVectorizer
CountVectorizer converts URL text into numerical features by identifying tokens and counting their occurrences. This allows the Machine Learning model to process URL text.
Classification: Logistic Regression
Logistic Regression learns patterns from the training data and predicts the most likely category for a given URL.
Training and Testing
The dataset is divided into two portions:
80% Training Data: Used to train the model.
20% Testing Data: Used to evaluate its performance.
The project uses stratified splitting to help preserve the distribution of categories in both sets.
Model Evaluation
The model is evaluated using:
Accuracy
Precision
Recall
F1-Score
7. Project Workflow Diagram
The following diagram illustrates the complete workflow of the project, from dataset preparation to URL prediction.
```mermaid
flowchart TD
    A([Start]) --> B[Load URL Dataset]
    B --> C[Preprocess Dataset]
    C --> D[Separate URLs and Categories]
    D --> E[Split Dataset: 80% Training / 20% Testing]
    E --> F[Apply CountVectorizer]
    F --> G[Train Logistic Regression Model]
    G --> H[Test Trained Model]
    H --> I[Evaluate Performance]
    I --> J[Save Model and Vectorizer using Joblib]
    J --> K[Load Saved Model in Python Program]
    K --> L[User Enters a URL]
    L --> M{Is URL Valid?}
    M -- No --> N[Display Invalid URL Message]
    N --> L
    M -- Yes --> O[Extract URL Features]
    O --> P[Predict URL Category]
    P --> Q[Calculate Prediction Confidence]
    Q --> R[Display Classification Result]
    R --> S([End / Enter Another URL])
```
8. Project Screenshots
The following sections are reserved for screenshots of the main parts of the project. Add the images to the `screenshots` folder using the filenames shown below.
Screenshot 1: Algorithm Code
This screenshot shows the Machine Learning algorithm, including dataset loading, feature extraction, model training, testing, and evaluation.
![Algorithm Code](screenshots/algorithm-code.png)
Screenshot 2: Trained Model Code
This screenshot shows the code responsible for saving the trained Machine Learning model and vectorizer using Joblib.
![Model Code](screenshots/model-code.png)
Screenshot 3: Final Program
This screenshot demonstrates the final URL Classification System running in the terminal, including URL input and the predicted category.
![Final Program](screenshots/final-program.png)
9. Project Structure
```text
URL_Classification_Project/
│
├── url.ipynb
├── url_predictor.py
├── url_model.joblib
├── url_classification_dataset.csv
├── README.md
│
└── screenshots/
    ├── algorithm-code.png
    ├── model-code.png
    └── final-program.png
```
10. How to Run the Project
Requirements
Install Python and the required libraries.
```bash
pip install scikit-learn==1.6.1 joblib pandas
```
The saved model was created using Scikit-learn 1.6.1, so using the same version is recommended for compatibility.
Running the Program
Download or clone the project repository.
Open the project folder.
Make sure `url_predictor.py` and `url_model.joblib` are in the same folder.
Open a terminal in that folder.
Run the following command:
```bash
python url_predictor.py
```
Enter a URL when prompted.
The program will display the predicted category and confidence score.
Type `exit` to close the program.
11. Features
Automatic URL classification.
Supports nine website categories.
Basic URL structure validation.
Machine Learning-based predictions.
Displays prediction confidence.
Reuses a previously trained model.
Interactive command-line interface.
12. Limitations
Classification depends on patterns learned from the training dataset.
The system may misclassify unfamiliar or unusual URLs.
Basic URL validation does not verify whether a website is actually accessible.
Prediction confidence does not guarantee that a classification is correct.
13. Future Improvements
Increase the size and diversity of the dataset.
Improve classification accuracy.
Experiment with other Machine Learning algorithms.
Develop a graphical user interface.
Add more website categories.
Improve URL validation and feature extraction.
14. Conclusion
The URL Classification System demonstrates how Supervised Machine Learning can be used to automatically categorize website URLs.
By combining CountVectorizer and Logistic Regression, the project transforms URL text into numerical features and uses a trained model to predict website categories.
The project also demonstrates model training, testing, evaluation, model saving, and practical implementation through a Python-based prediction program.
---
Project: URL Classification System Using Machine Learning  
Language: Python  
Algorithm: Logistic Regression  
Feature Extraction: CountVectorizer  
Model Storage: Joblib
