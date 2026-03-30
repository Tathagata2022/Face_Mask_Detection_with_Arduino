import os
os.environ['TF_USE_LEGACY_KERAS'] = '1'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

import cv2
import serial
import time
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.preprocessing.image import img_to_array

# --- 1. Setup Arduino ---
try:
    arduino = serial.Serial('/dev/ttyACM0', 9600) 
    time.sleep(2)
    print("Arduino connected successfully!")
except Exception as e:
    print(f"Arduino not found on /dev/ttyACM0. Running AI test mode only.")
    arduino = None

# --- 2. Load Models ---
print("Loading face detector...")
face_net = cv2.dnn.readNet("face_detector/res10_300x300_ssd_iter_140000.caffemodel", 
                           "face_detector/deploy.prototxt")
print("Loading mask detector...")
mask_net = load_model("mask_detector.h5", compile=False) 
print("Models loaded successfully! Starting camera...")

# --- 3. Setup Smart Timer & Distance Variables ---
last_mask_time = 0
door_is_open = False
current_distance = "Distance: -- cm" 

# --- 4. Setup Window with Optimized Display ---
fig, ax = plt.subplots()
# THIS FIXES IT: Makes the white top border taller so text isn't cut off
fig.subplots_adjust(top=0.80) 
plt.ion()
cap = cv2.VideoCapture(0)

# Create an initial blank image object
blank_frame = np.zeros((480, 640, 3), np.uint8)
im = ax.imshow(blank_frame)

while True:
    ret, frame = cap.read()
    if not ret: break
    
    (h, w) = frame.shape[:2]
    
    # --- NON-BLOCKING SERIAL READ ---
    if arduino and arduino.in_waiting > 0:
        try:
            serial_line = arduino.readline()
            serial_data = serial_line.decode('utf-8').strip()
            if serial_data.startswith("Distance:"):
                current_distance = serial_data
        except:
            pass

    # --- FACE & MASK DETECTION ---
    blob = cv2.dnn.blobFromImage(frame, 1.0, (300, 300), (104.0, 177.0, 123.0))
    face_net.setInput(blob)
    detections = face_net.forward()
    
    main_status_text = ""
    status_text_color = "black" 

    for i in range(0, detections.shape[2]):
        confidence = detections[0, 0, i, 2]
        if confidence > 0.5:
            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            (startX, startY, endX, endY) = box.astype("int")
            
            face = frame[max(0, startY):min(h-1, endY), max(0, startX):min(w-1, endX)]
            if face.size > 0:
                face_rgb = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
                face_input = cv2.resize(face_rgb, (224, 224))
                face_input = img_to_array(face_input)
                face_input = preprocess_input(face_input)
                face_input = np.expand_dims(face_input, axis=0)
                
                (mask, withoutMask) = mask_net.predict(face_input, verbose=0)[0]
                label = "Mask" if mask > withoutMask else "No Mask"
                
                cv2_color = (0, 255, 0) if label == "Mask" else (0, 0, 255) 
                
                cv2.rectangle(frame, (startX, startY), (endX, endY), cv2_color, 4)
                
                cv2.rectangle(frame, (startX, startY - 30), (startX + 140, startY), cv2_color, cv2.FILLED)
                label_color = (0, 0, 0) if label == "Mask" else (255, 255, 255)
                cv2.putText(frame, label, (startX + 10, startY - 7), cv2.FONT_HERSHEY_SIMPLEX, 0.8, label_color, 2)

                if label == "Mask":
                    main_status_text = "ACCESS GRANTED"
                    status_text_color = "green" 
                else:
                    main_status_text = "ACCESS DENIED"
                    status_text_color = "red" 

                # --- SMART TRIGGER ---
                if label == "Mask" and mask > 0.90:
                    last_mask_time = time.time()
                    if not door_is_open:
                        if arduino: arduino.write(b'O')
                        door_is_open = True
                        print("🟢 MASK DETECTED - OPENING DOOR")

    # --- AUTO-CLOSE LOGIC ---
    if door_is_open and (time.time() - last_mask_time > 2.0):
        if arduino: arduino.write(b'C')
        door_is_open = False
        print("🔴 NO MASK - CLOSING DOOR")

    # --- Update the Display ---
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    im.set_data(frame_rgb)
    
    # FIXED: Lowered the coordinates so the text is fully visible in the white bar
    ax.set_title(main_status_text, color=status_text_color, fontsize=14, fontweight='bold')
    fig.suptitle(f"{current_distance}", color='blue', fontsize=15, fontweight='bold', y=0.96)
    
    plt.pause(0.01)

    if not plt.fignum_exists(fig.number):
        break

# --- Cleanup ---
cap.release()
plt.close()
if arduino: arduino.close()
print("Closing down successfully!")