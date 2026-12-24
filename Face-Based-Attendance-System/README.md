# Face-Based Attendance System

A notebook-based computer vision project demonstrating face detection, image preprocessing, an OpenCV LBPH face recognizer and attendance logging.

## Setup

1. Create a Python environment and install dependencies: pip install -r requirements.txt.
2. For detection exercises, provide an authorized local image called sample_image.jpg.
3. For the attendance demo, organize consented images locally in dataset/person_label/image.jpg folders.
4. Open Attendance System.ipynb in Jupyter, run the training cell to generate face_model.xml and labels.npy, then use the demo cell with your webcam if appropriate. Attendance logs are local.

The original bulk actor-photo dataset and generated face-recognition model are not included in this public repository (redistribution rights are unverified and the model exceeds GitHub's regular file limit). Do not commit facial data, generated biometric models or real attendance logs. This is an educational demo; do not deploy for actual identity or attendance decisions without informed consent, appropriate privacy safeguards, and independent validation.
