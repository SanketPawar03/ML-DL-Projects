# YouTube Sentiment Analysis

A notebook-based NLP project exploring comment sentiment classification using Python, NLTK, TF-IDF, class balancing and an SVM classifier.

## Setup

1. Install dependencies: pip install -r requirements.txt.
2. Supply a local, authorized CSV named YoutubeCommentsDataSet.csv containing Comment and Sentiment columns.
3. Open the training notebook from this directory in Jupyter. It preprocesses text, trains the SVM pipeline and exports pipeline_model.txt.
4. Use the pipeline demo notebook for inference after training.

The original dataset and serialized model artifacts are not included in this public source-only copy. The legacy direct model demo requires locally supplied model.txt, vector.txt and text_preprocessing.txt pickle files from the original project. Load only trusted pickles; retraining is recommended. Runtime compatibility and accuracy have not been independently tested.
