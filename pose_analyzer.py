import numpy as np
from typing import Dict, List
from utils import calculate_angle

class PoseAnalyzer:
    """
    Analyzes keypoints to identify common yoga poses.
    """
    def __init__(self):
        self.known_poses = {
            "warrior_ii": self.is_warrior_ii,
            "tree_pose": self.is_tree_pose,
            "downward_dog": self.is_downward_dog,
        }

    def get_pose(self, keypoints: List[Dict]) -> str:
        """Identifies the yoga pose from the given keypoints."""
        if not keypoints or len(keypoints) < 33:
            return "unknown"
        
        for pose_name, checker_function in self.known_poses.items():
            if checker_function(keypoints):
                return pose_name
        
        return "unknown"

    def is_warrior_ii(self, keypoints: List[Dict]) -> bool:
        """Checks for Warrior II pose."""
        left_shoulder = [keypoints[11]['x'], keypoints[11]['y']]
        left_elbow = [keypoints[13]['x'], keypoints[13]['y']]
        left_wrist = [keypoints[15]['x'], keypoints[15]['y']]
        left_hip = [keypoints[23]['x'], keypoints[23]['y']]
        left_knee = [keypoints[25]['x'], keypoints[25]['y']]
        
        # Check if one arm is straight and raised
        arm_angle = calculate_angle(left_shoulder, left_elbow, left_wrist)
        # Check if the front leg is bent
        leg_angle = calculate_angle(left_hip, left_knee, [keypoints[27]['x'], keypoints[27]['y']])
        
        return arm_angle > 140 and 80 < leg_angle < 130

    def is_tree_pose(self, keypoints: List[Dict]) -> bool:
        """Checks for Tree Pose."""
        left_hip = [keypoints[23]['x'], keypoints[23]['y']]
        left_knee = [keypoints[25]['x'], keypoints[25]['y']]
        left_ankle = [keypoints[27]['x'], keypoints[27]['y']]
        right_knee = [keypoints[26]['x'], keypoints[26]['y']]
        right_ankle = [keypoints[28]['x'], keypoints[28]['y']]

        # Check for a straight standing leg
        standing_leg_angle = calculate_angle(left_hip, left_knee, left_ankle)
        # Check if the other foot is raised
        foot_raised = right_ankle[1] < left_ankle[1] and np.linalg.norm(np.array(right_ankle) - np.array(left_knee)) < 100

        return standing_leg_angle > 160 and foot_raised

    def is_downward_dog(self, keypoints: List[Dict]) -> bool:
        """Checks for Downward Dog pose."""
        left_shoulder = [keypoints[11]['x'], keypoints[11]['y']]
        left_hip = [keypoints[23]['x'], keypoints[23]['y']]
        left_knee = [keypoints[25]['x'], keypoints[25]['y']]
        left_ankle = [keypoints[27]['x'], keypoints[27]['y']]
        
        # Check for the inverted 'V' shape (piked hips)
        hip_angle = calculate_angle(left_shoulder, left_hip, left_knee)
        # Check for straight legs
        leg_angle = calculate_angle(left_hip, left_knee, left_ankle)

        return hip_angle < 120 and leg_angle > 150