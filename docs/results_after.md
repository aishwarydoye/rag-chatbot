# Test results: after

## Q1. What is supervised learning?
Type: In documents

Supervised learning uses data that has correct answers, called labels. It includes tasks such as classification, which predicts a category (e.g., whether an email is spam), and regression, which predicts a number (e.g., the price of a house).  

Sources: 01_machine_learning_basics.pdf, page 1

### Retrieved chunks

1. **01_machine_learning_basics.pdf** (page 1, score 0.73)
   > Traditional programming takes rules and data and produces answers. Machine learning takes data and known answers and produces the rules. It is useful when rules are hard to write, such as recognising faces or detecting spam. Types of learning Supervised learning uses data that has correct answers, called labels. Classification predicts a category, for example whether an email is spam. Regression predicts a number, for example the price of a house.

2. **01_machine_learning_basics.pdf** (page 1, score 0.70)
   > price of a house. Unsupervised learning uses data without labels. Clustering groups similar items together, for example grouping customers by buying behaviour. Dimensionality reduction represents data with fewer features while keeping most of the useful information. Reinforcement learning trains an agent that takes actions in an environment and receives rewards. The agent learns which actions give the highest total reward over time. It is used in games and robotics. Common algorithms

3. **01_machine_learning_basics.pdf** (page 1, score 0.68)
   > K-nearest neighbours predicts using the most similar examples in the training data. K-means is a clustering algorithm that assigns each point to the nearest of k cluster centres and then moves the centres until they stop changing. A support vector machine looks for the boundary that leaves the widest margin between classes. Data splits A dataset is usually split into three parts. The training set is used to fit the model. The validation set

4. **01_machine_learning_basics.pdf** (page 1, score 0.68)
   > Machine Learning Basics (sample study notes) What is machine learning Machine learning is a branch of artificial intelligence in which a program learns patterns from data instead of following rules written by hand. The learned result is called a model. A model takes an input, called features, and produces an output, called a prediction. Traditional programming takes rules and data and produces answers. Machine learning takes data

## Q2. What are its two main types?
Type: Follow-up
Rewritten query: `What are the two main types of supervised learning?`

The two main types of supervised learning are **classification** and **regression**.  

Sources: 01_machine_learning_basics.pdf, page 1

### Retrieved chunks

1. **01_machine_learning_basics.pdf** (page 1, score 0.72)
   > Traditional programming takes rules and data and produces answers. Machine learning takes data and known answers and produces the rules. It is useful when rules are hard to write, such as recognising faces or detecting spam. Types of learning Supervised learning uses data that has correct answers, called labels. Classification predicts a category, for example whether an email is spam. Regression predicts a number, for example the price of a house.

2. **01_machine_learning_basics.pdf** (page 1, score 0.71)
   > price of a house. Unsupervised learning uses data without labels. Clustering groups similar items together, for example grouping customers by buying behaviour. Dimensionality reduction represents data with fewer features while keeping most of the useful information. Reinforcement learning trains an agent that takes actions in an environment and receives rewards. The agent learns which actions give the highest total reward over time. It is used in games and robotics. Common algorithms

3. **02_deep_learning.pdf** (page 1, score 0.69)
   > Cross-entropy loss is common for classification and mean squared error is common for regression. Backpropagation calculates how much each weight contributed to the loss. Gradient descent then updates the weights in the direction that lowers the loss. The learning rate controls the size of each update. If it is too high, training can become unstable. If it is too low, training is very slow. A batch is a small group of examples processed before one weight update. An epoch is one full

4. **01_machine_learning_basics.pdf** (page 1, score 0.68)
   > K-nearest neighbours predicts using the most similar examples in the training data. K-means is a clustering algorithm that assigns each point to the nearest of k cluster centres and then moves the centres until they stop changing. A support vector machine looks for the boundary that leaves the widest margin between classes. Data splits A dataset is usually split into three parts. The training set is used to fit the model. The validation set

## Q3. What does the learning rate control?
Type: In documents
Rewritten query: `What does the learning rate control in machine learning?`

The learning rate controls the size of each weight update during training.  

Sources: 02_deep_learning.pdf page 1

### Retrieved chunks

1. **02_deep_learning.pdf** (page 1, score 0.72)
   > Cross-entropy loss is common for classification and mean squared error is common for regression. Backpropagation calculates how much each weight contributed to the loss. Gradient descent then updates the weights in the direction that lowers the loss. The learning rate controls the size of each update. If it is too high, training can become unstable. If it is too low, training is very slow. A batch is a small group of examples processed before one weight update. An epoch is one full

2. **02_deep_learning.pdf** (page 1, score 0.68)
   > A batch is a small group of examples processed before one weight update. An epoch is one full pass over the training data. Adam is a popular optimiser that adapts the step size for each weight. Common problems The vanishing gradient problem occurs when gradients become very small in early layers, so those layers learn very slowly. ReLU activations, residual connections and normalisation help to reduce it.

3. **02_deep_learning.pdf** (page 1, score 0.66)
   > prediction. Activation functions Activation functions let a network learn non-linear patterns. ReLU outputs zero for negative inputs and keeps positive inputs unchanged. Sigmoid gives a value between 0 and 1. Softmax turns a list of scores into probabilities that add up to 1. Training Training works by reducing a loss function, which measures how wrong the predictions are. Cross-entropy loss is common for classification and mean squared error is common for regression.

4. **04_model_evaluation.pdf** (page 1, score 0.66)
   > early when validation loss stops improving. Bias is error from assumptions that are too simple. Variance is error from being too sensitive to the training data. Improving one often worsens the other, which is called the bias-variance trade-off. Cross-validation Cross-validation splits the data into k parts. The model is trained k times, each time testing on a different part, and the scores are averaged. It gives a more reliable estimate than a single split, especially for small datasets.

## Q4. What happens if it is too high?
Type: Follow-up
Rewritten query: `What happens if the learning rate is too high?`

If the learning rate is too high, training can become unstable.  

Sources: 02_deep_learning.pdf page 1

### Retrieved chunks

1. **02_deep_learning.pdf** (page 1, score 0.71)
   > Cross-entropy loss is common for classification and mean squared error is common for regression. Backpropagation calculates how much each weight contributed to the loss. Gradient descent then updates the weights in the direction that lowers the loss. The learning rate controls the size of each update. If it is too high, training can become unstable. If it is too low, training is very slow. A batch is a small group of examples processed before one weight update. An epoch is one full

2. **02_deep_learning.pdf** (page 1, score 0.68)
   > A batch is a small group of examples processed before one weight update. An epoch is one full pass over the training data. Adam is a popular optimiser that adapts the step size for each weight. Common problems The vanishing gradient problem occurs when gradients become very small in early layers, so those layers learn very slowly. ReLU activations, residual connections and normalisation help to reduce it.

3. **04_model_evaluation.pdf** (page 1, score 0.67)
   > is good performance on training data and poor performance on new data. Underfitting happens when a model is too simple to learn the pattern. It performs poorly on both training and new data. Overfitting can be reduced by collecting more data, using data augmentation, choosing a simpler model, applying L1 or L2 regularization, using dropout in neural networks and stopping training early when validation loss stops improving.

4. **04_model_evaluation.pdf** (page 1, score 0.66)
   > early when validation loss stops improving. Bias is error from assumptions that are too simple. Variance is error from being too sensitive to the training data. Improving one often worsens the other, which is called the bias-variance trade-off. Cross-validation Cross-validation splits the data into k parts. The model is trained k times, each time testing on a different part, and the scores are averaged. It gives a more reliable estimate than a single split, especially for small datasets.

## Q5. What is hallucination in an LLM?
Type: In documents
Rewritten query: `What is hallucination in a large language model?`

Hallucination is when a large language model gives an answer that sounds correct but is actually false.  

Sources: 03_llm_and_rag.pdf, page 1

### Retrieved chunks

1. **03_llm_and_rag.pdf** (page 1, score 0.77)
   > prompting. Hallucination An LLM can give an answer that sounds correct but is false. This is called hallucination. It is more likely when the model does not have the needed information. Telling the model to answer only from the given text and to admit when it does not know reduces the risk, but does not remove it. Retrieval-Augmented Generation Retrieval-Augmented Generation (RAG) first searches a knowledge base for text related to the

2. **03_llm_and_rag.pdf** (page 1, score 0.76)
   > The context window is the maximum number of tokens a model can consider at one time. Temperature controls how random the output is. A low temperature gives more predictable answers. Prompting A prompt is the instruction and information given to a model. Clear instructions, relevant context and examples usually improve the answer. Giving a few examples in the prompt is called few-shot prompting. Hallucination

3. **03_llm_and_rag.pdf** (page 1, score 0.72)
   > Retrieval-Augmented Generation (RAG) first searches a knowledge base for text related to the question and then gives that text to the LLM along with the question. RAG reduces hallucination and lets the model use private or recent information without retraining. A RAG system has two stages. In the indexing stage, documents are loaded, split into chunks, converted into embeddings and stored. In the query stage, the question is converted into an

4. **03_llm_and_rag.pdf** (page 1, score 0.69)
   > Language Models and RAG (sample study notes) Large language models A large language model (LLM) is a neural network trained on a large amount of text to predict the next token. A token is a word or a part of a word. Most modern LLMs are based on the Transformer architecture. The Transformer uses attention, which lets the model decide which other tokens are most relevant when it processes a token. The context window is the maximum number of tokens a model can consider at one time.

## Q6. What is the difference between precision and recall?
Type: In documents

Precision is the proportion of instances that the model predicts as positive that are actually positive.  
Recall is the proportion of all actual positive instances that the model correctly predicts as positive.  

Thus, precision tells you how accurate the positive predictions are, while recall tells you how many of the true positives the model is able to capture.  

Sources: 04_model_evaluation.pdf, page 1

### Retrieved chunks

1. **04_model_evaluation.pdf** (page 1, score 0.74)
   > positives that the model found. The F1 score is the harmonic mean of precision and recall. Precision matters more when a false alarm is costly, such as marking a real email as spam. Recall matters more when a missed case is costly, such as failing to detect a disease. The ROC curve plots the true positive rate against the false positive rate at different thresholds. The area under it, called AUC, is 1 for a perfect model and 0.5 for random guessing. Regression metrics

2. **04_model_evaluation.pdf** (page 1, score 0.70)
   > Model Evaluation (sample study notes) Classification metrics Accuracy is the share of predictions that are correct. It can be misleading when classes are imbalanced. If 99 out of 100 transactions are normal, a model that always says normal has 99 percent accuracy but finds no fraud. A confusion matrix counts true positives, true negatives, false positives and false negatives. Precision is the share of predicted positives that are truly positive. Recall is the share of actual

3. **04_model_evaluation.pdf** (page 1, score 0.67)
   > area under it, called AUC, is 1 for a perfect model and 0.5 for random guessing. Regression metrics For regression, mean absolute error (MAE) is the average size of the errors. Root mean squared error (RMSE) gives more weight to large errors. R-squared shows how much of the variation in the target the model explains. Overfitting and underfitting Overfitting happens when a model learns the training data too closely, including its noise. The sign

4. **01_machine_learning_basics.pdf** (page 1, score 0.64)
   > K-nearest neighbours predicts using the most similar examples in the training data. K-means is a clustering algorithm that assigns each point to the nearest of k cluster centres and then moves the centres until they stop changing. A support vector machine looks for the boundary that leaves the widest margin between classes. Data splits A dataset is usually split into three parts. The training set is used to fit the model. The validation set

## Q7. What is overfitting and how can it be reduced?
Type: Two sections
Rewritten query: `What is overfitting in machine learning and how can it be reduced?`

Overfitting occurs when a model learns the training data too closely, including its noise, so that it performs poorly on new data. It can be reduced by:

* collecting more data  
* using data augmentation  
* choosing a simpler model  
* applying L1 or L2 regularization  
* using dropout in neural networks  
* stopping training early when validation loss stops improving  

Sources: 04_model_evaluation.pdf page 1

### Retrieved chunks

1. **04_model_evaluation.pdf** (page 1, score 0.76)
   > is good performance on training data and poor performance on new data. Underfitting happens when a model is too simple to learn the pattern. It performs poorly on both training and new data. Overfitting can be reduced by collecting more data, using data augmentation, choosing a simpler model, applying L1 or L2 regularization, using dropout in neural networks and stopping training early when validation loss stops improving.

2. **04_model_evaluation.pdf** (page 1, score 0.71)
   > early when validation loss stops improving. Bias is error from assumptions that are too simple. Variance is error from being too sensitive to the training data. Improving one often worsens the other, which is called the bias-variance trade-off. Cross-validation Cross-validation splits the data into k parts. The model is trained k times, each time testing on a different part, and the scores are averaged. It gives a more reliable estimate than a single split, especially for small datasets.

3. **04_model_evaluation.pdf** (page 1, score 0.69)
   > especially for small datasets. After deployment Data drift happens when the data seen in real use becomes different from the training data. Model performance should be monitored and the model retrained when needed.

4. **04_model_evaluation.pdf** (page 1, score 0.69)
   > area under it, called AUC, is 1 for a perfect model and 0.5 for random guessing. Regression metrics For regression, mean absolute error (MAE) is the average size of the errors. Root mean squared error (RMSE) gives more weight to large errors. R-squared shows how much of the variation in the target the model explains. Overfitting and underfitting Overfitting happens when a model learns the training data too closely, including its noise. The sign

## Q8. How do embeddings and chunking help a RAG system?
Type: Two sections
Rewritten query: `How do embeddings and chunking improve retrieval‑augmented generation (RAG) systems?`

Embeddings and chunking improve RAG systems by making the retrieval of relevant information both efficient and context‑appropriate.  

* **Embeddings** turn text into numeric vectors that capture meaning. Texts with similar meaning have embeddings that are close together, and cosine similarity is used to measure this closeness. A vector database (e.g., FAISS, Chroma, Qdrant) stores these embeddings and can quickly retrieve the nearest ones, allowing the system to pull in the most relevant chunks for a given question.  

* **Chunking** splits documents into smaller pieces before embedding. If chunks are too large they mix several topics, and if they are too small they lose context. By choosing an appropriate chunk size and adding overlap between neighbouring chunks, the system ensures that retrieved chunks are coherent and contain enough context for the LLM to generate accurate answers.  

Together, embeddings enable fast, similarity‑based retrieval, while chunking ensures that the retrieved text is of suitable granularity and context, reducing hallucination and improving answer quality.  

Sources: 03_llm_and_rag.pdf, page 1

### Retrieved chunks

1. **03_llm_and_rag.pdf** (page 1, score 0.81)
   > Retrieval-Augmented Generation (RAG) first searches a knowledge base for text related to the question and then gives that text to the LLM along with the question. RAG reduces hallucination and lets the model use private or recent information without retraining. A RAG system has two stages. In the indexing stage, documents are loaded, split into chunks, converted into embeddings and stored. In the query stage, the question is converted into an

2. **03_llm_and_rag.pdf** (page 1, score 0.79)
   > converted into embeddings and stored. In the query stage, the question is converted into an embedding, similar chunks are retrieved and the LLM writes the answer. Embeddings and vector databases An embedding is a list of numbers that represents the meaning of a text. Texts with similar meaning have embeddings that are close together. Cosine similarity is a common way to measure how close two embeddings are.

3. **03_llm_and_rag.pdf** (page 1, score 0.74)
   > two embeddings are. A vector database, such as FAISS, Chroma or Qdrant, stores embeddings and searches for the closest ones. FAISS is strictly a library for similarity search rather than a full database. Chunking Documents are split into smaller pieces called chunks before embedding. Chunks that are too large mix several topics. Chunks that are too small lose context. Overlap repeats some text between neighbouring chunks. LangChain

4. **03_llm_and_rag.pdf** (page 1, score 0.74)
   > neighbouring chunks. LangChain LangChain is a framework for building applications with language models. It provides common building blocks such as text splitters, embedding models, vector stores, prompt templates and chat models, which can be connected into a chain.

## Q9. What is the vanishing gradient problem and what reduces it?
Type: In documents
Rewritten query: `Vanishing gradient problem definition and methods to reduce it`

The vanishing gradient problem occurs when gradients become very small in early layers, so those layers learn very slowly.  
Methods to reduce it include using ReLU activations, residual connections, and normalisation.  

Sources: 02_deep_learning.pdf, page 1

### Retrieved chunks

1. **02_deep_learning.pdf** (page 1, score 0.73)
   > A batch is a small group of examples processed before one weight update. An epoch is one full pass over the training data. Adam is a popular optimiser that adapts the step size for each weight. Common problems The vanishing gradient problem occurs when gradients become very small in early layers, so those layers learn very slowly. ReLU activations, residual connections and normalisation help to reduce it.

2. **02_deep_learning.pdf** (page 1, score 0.70)
   > Dropout randomly turns off some neurons during training so that the network does not depend too much on any one of them. Batch normalisation keeps the values inside the network in a stable range and often speeds up training. Architectures Convolutional neural networks (CNNs) are widely used for images because their filters detect local features such as edges and shapes. Pooling layers reduce the size of the feature maps.

3. **02_deep_learning.pdf** (page 1, score 0.69)
   > Cross-entropy loss is common for classification and mean squared error is common for regression. Backpropagation calculates how much each weight contributed to the loss. Gradient descent then updates the weights in the direction that lowers the loss. The learning rate controls the size of each update. If it is too high, training can become unstable. If it is too low, training is very slow. A batch is a small group of examples processed before one weight update. An epoch is one full

4. **02_deep_learning.pdf** (page 1, score 0.67)
   > It needs less data and less computing power than training from scratch. Often the early layers are frozen and only the last layers are trained first.

## Q10. What is the price of gold today?
Type: Not in documents

The available information is insufficient to answer this question.

### Retrieved chunks

1. **01_machine_learning_basics.pdf** (page 1, score 0.54)
   > price of a house. Unsupervised learning uses data without labels. Clustering groups similar items together, for example grouping customers by buying behaviour. Dimensionality reduction represents data with fewer features while keeping most of the useful information. Reinforcement learning trains an agent that takes actions in an environment and receives rewards. The agent learns which actions give the highest total reward over time. It is used in games and robotics. Common algorithms

2. **02_deep_learning.pdf** (page 1, score 0.54)
   > Cross-entropy loss is common for classification and mean squared error is common for regression. Backpropagation calculates how much each weight contributed to the loss. Gradient descent then updates the weights in the direction that lowers the loss. The learning rate controls the size of each update. If it is too high, training can become unstable. If it is too low, training is very slow. A batch is a small group of examples processed before one weight update. An epoch is one full

3. **04_model_evaluation.pdf** (page 1, score 0.53)
   > positives that the model found. The F1 score is the harmonic mean of precision and recall. Precision matters more when a false alarm is costly, such as marking a real email as spam. Recall matters more when a missed case is costly, such as failing to detect a disease. The ROC curve plots the true positive rate against the false positive rate at different thresholds. The area under it, called AUC, is 1 for a perfect model and 0.5 for random guessing. Regression metrics

4. **04_model_evaluation.pdf** (page 1, score 0.53)
   > especially for small datasets. After deployment Data drift happens when the data seen in real use becomes different from the training data. Model performance should be monitored and the model retrained when needed.

## Q11. How does a random forest work?
Type: Not in documents
Rewritten query: `How does a random forest algorithm work?`

The available information is insufficient to answer this question.

### Retrieved chunks

1. **01_machine_learning_basics.pdf** (page 1, score 0.65)
   > price of a house. Unsupervised learning uses data without labels. Clustering groups similar items together, for example grouping customers by buying behaviour. Dimensionality reduction represents data with fewer features while keeping most of the useful information. Reinforcement learning trains an agent that takes actions in an environment and receives rewards. The agent learns which actions give the highest total reward over time. It is used in games and robotics. Common algorithms

2. **01_machine_learning_basics.pdf** (page 1, score 0.65)
   > robotics. Common algorithms Linear regression predicts a number as a weighted sum of the features. Logistic regression is used for classification and outputs a probability between 0 and 1. A decision tree splits the data using a series of questions about the features. It is easy to explain, but a very deep tree can memorise the training data. K-nearest neighbours predicts using the most similar examples in the training data. K-means is a

3. **01_machine_learning_basics.pdf** (page 1, score 0.65)
   > K-nearest neighbours predicts using the most similar examples in the training data. K-means is a clustering algorithm that assigns each point to the nearest of k cluster centres and then moves the centres until they stop changing. A support vector machine looks for the boundary that leaves the widest margin between classes. Data splits A dataset is usually split into three parts. The training set is used to fit the model. The validation set

4. **01_machine_learning_basics.pdf** (page 1, score 0.64)
   > is used to choose settings, called hyperparameters. The test set is used only at the end to estimate performance on new data. Data leakage happens when information from the test set or from the future is used during training. It makes results look better than they really are. Data preparation Data preparation has a large effect on results. Missing values can be removed or filled with a typical value such as the median. Duplicate rows should be removed.

## Q12. What is XGBoost?
Type: Not in documents

The available information is insufficient to answer this question.

### Retrieved chunks

1. **01_machine_learning_basics.pdf** (page 1, score 0.66)
   > is used to choose settings, called hyperparameters. The test set is used only at the end to estimate performance on new data. Data leakage happens when information from the test set or from the future is used during training. It makes results look better than they really are. Data preparation Data preparation has a large effect on results. Missing values can be removed or filled with a typical value such as the median. Duplicate rows should be removed.

2. **04_model_evaluation.pdf** (page 1, score 0.66)
   > especially for small datasets. After deployment Data drift happens when the data seen in real use becomes different from the training data. Model performance should be monitored and the model retrained when needed.

3. **04_model_evaluation.pdf** (page 1, score 0.64)
   > area under it, called AUC, is 1 for a perfect model and 0.5 for random guessing. Regression metrics For regression, mean absolute error (MAE) is the average size of the errors. Root mean squared error (RMSE) gives more weight to large errors. R-squared shows how much of the variation in the target the model explains. Overfitting and underfitting Overfitting happens when a model learns the training data too closely, including its noise. The sign

4. **01_machine_learning_basics.pdf** (page 1, score 0.64)
   > price of a house. Unsupervised learning uses data without labels. Clustering groups similar items together, for example grouping customers by buying behaviour. Dimensionality reduction represents data with fewer features while keeping most of the useful information. Reinforcement learning trains an agent that takes actions in an environment and receives rewards. The agent learns which actions give the highest total reward over time. It is used in games and robotics. Common algorithms
