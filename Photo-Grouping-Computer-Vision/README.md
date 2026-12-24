# Photo Grouping — Computer Vision

An educational notebook that extracts face regions with an OpenCV Haar cascade, converts images into numerical features and explores K-Means clustering with an elbow plot.

## Usage

- Install requirements with pip install -r requirements.txt.
- Make a local copy of images that you are authorized to process in a folder named photo. Create local folders named face image and group image.
- Open the notebook from this directory; its preprocessing step renames the input copies.
- The notebook is experimental: the original clustering cell references an undefined x variable, and the output loop selects cluster zero instead of the loop index. Review these before running the complete pipeline.

The original bulk actor photos and derived photo groups are omitted from the public source repository because their rights and consent are not verified. Do not commit photos or face crops; do not use the prototype for real identity decisions. Runtime results have not been tested.
