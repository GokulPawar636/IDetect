from ultralytics import YOLO

model = YOLO("yolov8s.pt")


model.train(
    data="dataset.yaml",   
    epochs=80,             
    imgsz=640,             
    degrees=45,            
    translate=0.1,         
    scale=0.5,            
    shear=10              
)

print("Training completed successfully!")