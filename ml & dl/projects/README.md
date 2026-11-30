# Project notes

## 1. Student score prediction
[Notebook](01_student_score.ipynb) · [Dataset](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)

- **Goal:** predict a student's math score.
- **Steps:** checked for missing and duplicate rows, turned text columns into numbers, split the data 80/20, trained linear regression.
- **Result:** RMSE 5.39 (typically off by about 5 marks), R² 0.88.
- **Learnt:** how regression works and how to measure its error.

## 2. Spam classifier
[Notebook](02_spam_classifier.ipynb) · [Dataset](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset)

- **Goal:** tell whether a text message is spam.
- **Steps:** removed duplicates, cleaned the text, turned words into numbers with TF-IDF, trained logistic regression.
- **Result:** accuracy 97.6%, precision 92.1%, recall 88.5%.
- **Learnt:** accuracy alone is not enough when one class is much smaller. I also tried the model on my own messages.

## 3. Customer segmentation
[Notebook](03_customer_segments.ipynb) · [Dataset](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python)

- **Goal:** group mall customers by income and spending score.
- **Steps:** used the elbow method to pick the number of groups, ran K-means, plotted the groups.
- **Result:** 5 groups.

| Group | Average age | Description |
|---|---|---|
| 0 | 42.7 | Middle income, average spending |
| 1 | 32.7 | High income, high spending |
| 2 | 25.3 | Low income, high spending |
| 3 | 41.1 | High income, low spending |
| 4 | 45.2 | Low income, low spending |

- **Learnt:** clustering finds groups in data that has no labels.

## 4. Handwritten digit recognizer
[Notebook](04_digit_recognizer.ipynb) · Dataset: MNIST (included with Keras)

- **Goal:** recognise handwritten digits from 0 to 9.
- **Steps:** scaled pixel values, built a network with one hidden layer, trained for 5 epochs.
- **Result:** test accuracy 97.4%.
- **Learnt:** the basic parts of a neural network.

## 5. Cats vs dogs
[Notebook](05_cats_vs_dogs.ipynb) · [Dataset](https://www.kaggle.com/datasets/tongpython/cat-and-dog)

- **Goal:** decide whether a photo shows a cat or a dog.
- **Steps:** loaded images, added data augmentation, trained a small CNN with dropout for 8 epochs.
- **Result:** test accuracy 73.6%.
- **Learnt:** training and validation accuracy rose together, so there was no sign of overfitting. More epochs may improve the result.

## 6. Tweet sentiment
[Notebook](06_tweet_sentiment.ipynb) · [Dataset](https://www.kaggle.com/datasets/jp797498e/twitter-entity-sentiment-analysis)

- **Goal:** decide whether a tweet is positive or negative.
- **Steps:** cleaned the text, turned words into number sequences, trained an embedding and LSTM model.
- **Result:** 95.7% on the full test set, but about 77% of those tweets also appeared in the training data. On the 122 tweets that did not, accuracy was **88.5%**.
- **Learnt:** a very high score can come from data leakage, so check for overlap. The unseen set is small, so 88.5% is only a rough guide.
