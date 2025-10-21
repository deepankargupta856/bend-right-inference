import cv2
import mediapipe as mp
import numpy as np
from typing import List, Dict, Any

class PoseDetector:
    """
    Handles pose detection using the MediaPipe Pose model.
    """
    def __init__(self, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
            model_complexity=1
        )

    def detect(self, image: np.ndarray) -> Any:
        """Detects pose landmarks in an image."""
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.pose.process(image_rgb)
        return results
        
    def extract_keypoints(self, detection_result: Any, image_width: int, image_height: int) -> List[Dict]:
        """
        Extracts keypoints into a structured list of dictionaries.
        """
        keypoints = []
        if detection_result and detection_result.pose_landmarks:
            for i, lm in enumerate(detection_result.pose_landmarks.landmark):
                keypoints.append({
                    'part_id': i,
                    'x': lm.x * image_width,
                    'y': lm.y * image_height,
                    'z': lm.z,
                    'visibility': lm.visibility
                })
        return keypoints

