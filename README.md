# AI Learning

My beginner practice in **Machine Learning**, **Deep Learning** and **Generative AI**.

I started from the basics and learnt one topic at a time, with a small project for each. The goal is to get hands-on with the fundamentals I need for the next part of my AI journey.

## Projects

| # | Project | Type | Model | Result |
|---|---|---|---|---|
| 1 | [Student score prediction](ml%20%26%20dl/projects/01_student_score.ipynb) | Regression | Linear regression | RMSE 5.39, R² 0.88 |
| 2 | [Spam classifier](ml%20%26%20dl/projects/02_spam_classifier.ipynb) | Classification | Logistic regression | Accuracy 97.6% |
| 3 | [Customer segmentation](ml%20%26%20dl/projects/03_customer_segments.ipynb) | Clustering | K-means | 5 customer groups |
| 4 | [Handwritten digit recognizer](ml%20%26%20dl/projects/04_digit_recognizer.ipynb) | Deep learning | Neural network | Test accuracy 97.4% |
| 5 | [Cats vs dogs](ml%20%26%20dl/projects/05_cats_vs_dogs.ipynb) | Deep learning | CNN | Test accuracy 73.6% |
| 6 | [Tweet sentiment](ml%20%26%20dl/projects/06_tweet_sentiment.ipynb) | Deep learning | LSTM | 88.5% on unseen tweets |

Short notes on each project are in the [projects folder](ml%20%26%20dl/projects/README.md).

## What I practised

**Machine learning**
- Supervised and unsupervised learning
- Checking and preparing data
- Splitting data into training and testing sets
- Measuring a model: MSE, RMSE, R², accuracy, precision, recall, confusion matrix
- Choosing the number of clusters with the elbow method

**Deep learning**
- Neurons, layers, weights and activation functions
- Loss functions and training in epochs
- Convolution, pooling, dropout and data augmentation
- Text preprocessing, word embeddings and LSTM
- Spotting overfitting and data leakage

## Tools

Python, pandas, scikit-learn, TensorFlow / Keras, Matplotlib, Seaborn and Google Colab.

## How to run

1. Open [Google Colab](https://colab.research.google.com).
2. Upload any notebook from this repository.
3. For projects 5 and 6, choose **Runtime → Change runtime type → T4 GPU**.
4. Click **Runtime → Run all**.

The datasets are downloaded by the notebooks, so they are not stored here.

## Generative AI

| # | Project | What it does | Built with |
|---|---|---|---|
| 1 | [Resume screening](gen-ai/01-resume-screening/README.md) | Compares a resume with a job description | Python, Gemini API, FastAPI, Streamlit |
