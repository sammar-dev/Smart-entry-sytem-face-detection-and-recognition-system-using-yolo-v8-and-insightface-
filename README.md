I-Powered Face Detection and Recognition System (YOLOv8 + InsightFace)

This project is an AI-based real-time face detection and recognition system designed for smart entry and attendance monitoring. The system combines modern computer vision and deep learning techniques to accurately detect and identify individuals from a live camera feed.

🚀 Overview

The system uses YOLOv8 for fast and accurate face detection and InsightFace for generating facial embeddings and performing identity recognition. It can capture faces from a webcam or CCTV stream, recognize registered individuals, and log their entry or exit time in a database.

This project demonstrates the integration of deep learning, computer vision, and real-time data processing to build a practical AI application.

⚙️ Key Features

Real-time face detection using YOLOv8

Accurate face recognition using InsightFace embeddings

Live camera processing via webcam or CCTV

Automatic identity matching with stored face embeddings

Entry and exit time logging into a database

Scalable architecture for security systems, attendance tracking, and smart access control

🧠 Technologies Used

Python

YOLOv8 (Ultralytics)

InsightFace

OpenCV

NumPy

Streamlit (for interface)

SQLite / Database for logging

🔍 How the System Works

The camera captures a live video stream.

YOLOv8 detects faces in each frame.

Detected faces are passed to InsightFace to generate facial embeddings.

The embeddings are compared with stored embeddings in the database.

If a match is found, the system identifies the person.

The system logs the entry or exit timestamp for monitoring purposes.

🎯 Use Cases

Smart office entry systems

Automated attendance tracking

Security and surveillance systems

Access control in buildings or campuses

📌 Future Improvements

Improve recognition accuracy with larger datasets

Deploy the system as a web application

Integrate with CCTV networks

Add alert notifications for unknown faces

👨‍💻 Author

Sammar – AI/ML Engineer
Passionate about building real-world AI systems using Machine Learning, Deep Learning, and Computer Vision.
