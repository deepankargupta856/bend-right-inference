import uvicorn
from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.responses import JSONResponse
import numpy as np
import cv2
import traceback

from pose_detector import PoseDetector
from feedback_generator import FeedbackGenerator

app = FastAPI(title="Yoga Pose Correction API")

pose_detector = PoseDetector()
feedback_generator = FeedbackGenerator()

@app.post("/analyze-pose")
async def analyze_pose(selected_pose: str = Form(...), file: UploadFile = File(...)):
    """
    This endpoint receives an image and a selected pose, then returns text feedback.
    """
    try:
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if img is None:
            raise HTTPException(status_code=400, detail="Could not decode image.")

        # 1. Detect Pose Keypoints
        detection_result = pose_detector.detect(img)
        
        keypoints = []
        if detection_result.pose_landmarks:
            h, w, _ = img.shape
            keypoints = pose_detector.extract_keypoints(detection_result, w, h)
            
        # 2. Generate Text-Based Feedback for the selected pose
        feedback = feedback_generator.generate_feedback(selected_pose, keypoints)
        
        # 3. Construct Response
        response_data = {
            "feedback": feedback,
            "keypoints": keypoints 
        }

        return JSONResponse(content=response_data)

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)