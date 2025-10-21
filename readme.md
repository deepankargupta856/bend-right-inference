## Yoga Pose Correction Inference API

This project provides a modular, machine learning-based inference API for real-time yoga pose analysis and correction. It is designed as a microservice that can be easily integrated into a larger application with a dedicated frontend and backend.

The API accepts an image (representing a frame from a video feed), detects the user's pose using MediaPipe, identifies the yoga pose, and returns a correctness score with actionable feedback.

Features

Modular Architecture: The code is separated into distinct modules for pose detection, analysis, and feedback generation, making it easy to maintain and extend.

Pretrained Model: Uses the robust MediaPipe Pose model for accurate keypoint detection.

Real-time Feedback: Analyzes keypoints to provide a correctness score and simple, human-readable advice.

RESTful API: Built with FastAPI, providing a clean, modern, and well-documented API endpoint.

Structured JSON Output: Returns a detailed JSON object containing the pose name, correctness score, feedback, and all detected keypoints.

Project Structure

.
├── pose_detector.py      # Handles loading the MediaPipe model and detecting keypoints.
├── pose_analyzer.py      # Contains the logic to identify yoga poses and calculate angles.
├── feedback_generator.py # Generates scores and human-readable feedback.
├── main.py               # The main FastAPI application that exposes the /analyze-pose endpoint.
└── README.md             # This documentation file.


Deployment and Testing

1. Prerequisites

Python 3.8+

pip package manager

2. Installation

Clone the repository and install the required Python libraries.

# It's highly recommended to use a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install "fastapi[all]" uvicorn python-multipart mediapipe opencv-python-headless numpy


3. Running the API Server

Once the dependencies are installed, you can start the web server using uvicorn.

uvicorn main:app --reload


The --reload flag enables hot-reloading, which is useful for development. The server will be available at http://127.0.0.1:8000.

4. How to Test the API

You can test the API using FastAPI's built-in interactive documentation, or by sending a POST request with a tool like curl or Postman.

Using the Interactive Docs (Swagger UI)

Navigate to http://127.0.0.1:8000/docs in your web browser.

Expand the POST /analyze-pose endpoint.

Click "Try it out".

Under "Request body", click the "Choose File" button and select an image of a person doing a yoga pose (e.g., Warrior II).

Click the "Execute" button.

Scroll down to see the JSON response from the server.

Using curl

You can also send a request from your terminal. Make sure you have an image file (e.g., warrior2.jpg) in the same directory.

curl -X POST "[http://127.0.0.1:8000/analyze-pose](http://127.0.0.1:8000/analyze-pose)" \
-H "accept: application/json" \
-H "Content-Type: multipart/form-data" \
-F "file=@/path/to/your/warrior2.jpg"


Sample API Response

The API returns a well-structured JSON object. Here is an example of a successful response:

Example Request Format

Endpoint: /analyze-pose

Method: POST

Body: multipart/form-data with a key file containing the image data.

Example JSON Output

{
  "pose_name": "warrior_ii",
  "is_correct": false,
  "correctness_score": 0.5,
  "feedback": [
    "Straighten your left arm.",
    "Straighten your back (right) leg."
  ],
  "keypoints": [
    {
      "part_id": 0,
      "x": 412,
      "y": 135,
      "z": -0.6,
      "visibility": 0.99
    },
    {
      "part_id": 1,
      "x": 420,
      "y": 128,
      "z": -0.55,
      "visibility": 0.98
    },
    // ... more keypoints
  ]
}


This output can be consumed by a frontend application to display the feedback to the user and optionally overlay the keypoints on the video stream.