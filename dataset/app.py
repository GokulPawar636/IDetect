import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
from PIL import Image


model = YOLO("../dataset/runs/detect/train2/weights/best.pt")

st.title("🪪 ID Card Detection System")
st.write("Upload an image to detect ID card")


uploaded_file = st.file_uploader("Choose an image", type=["jpg", "png", "jpeg"])


col1, col2 = st.columns(2)

if uploaded_file is not None:

    image = Image.open(uploaded_file)
    img = np.array(image)

    
    with col1:
        st.subheader("Uploaded Image")
        st.image(image, use_container_width=True)

    if st.button("Detect ID Card"):

        results = model(img, conf=0.8)

        for r in results:
            boxes = r.boxes.xyxy
            confs = r.boxes.conf

            for i, box in enumerate(boxes):
                x1, y1, x2, y2 = map(int, box)
                confidence = float(confs[i])

                cv2.rectangle(img, (x1,y1), (x2,y2), (0,255,0), 3)

                label = f"ID Card {confidence:.2f}"

                cv2.putText(
                    img,
                    label,
                    (x1, y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0,255,0),
                    2
                )


        with col2:
            st.subheader("Detection Result")
            st.image(img, use_container_width=True)