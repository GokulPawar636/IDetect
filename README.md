# ID Card Detection System

## Project Description

- This project detects ID cards from images using a trained YOLOv8 object detection model.
- The system allows a user to upload an image and the model will automatically detect the ID    card and draw a bounding box with confidence score.

# Features

Upload an image
Detect ID card automatically
Draw bounding box around ID card
Show detection confidence score

# Technologies Used

Python
YOLOv8 (Ultralytics)
OpenCV
Streamlit
NumPy
Pillow

# Project Structure


IDetect
│
├── app.py                # Main Streamlit application
├── requirements.txt      # Required libraries
├── README.md             # Project documentation
│
└── runs
    └── detect
        └── train2
            └── weights
                └── best.pt   # Trained YOLO model


# System Requirements

Python 3.9.13 or higher

# Step 1: Install Required Libraries

Open terminal or command prompt inside the project folder and run:

pip install -r requirements.txt

# Step 2: Run the Application

Run the following command:

streamlit run app.py

the application will open automatically in your web browser.
Example:
http://localhost:8501

# Step 3: Use the Application

1. Upload an image containing an ID card.
2. Click the Detect ID Card button.
3. The system will detect the ID card and show:

   - Bounding box around the card
   - Confidence score of the detection.

# Example Output

Input Image:
Image containing ID card.

Output:
The detected ID card with a bounding box and confidence score displayed.

# Model Information

The trained model file is stored here:

runs/detect/train2/weights/best.pt
