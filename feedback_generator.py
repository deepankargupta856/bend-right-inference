from typing import List, Tuple, Dict
from utils import calculate_angle

class FeedbackGenerator:
    """
    Generates specific, text-based feedback for selected yoga poses.
    """
    def generate_feedback(self, selected_pose: str, keypoints: List[Dict]) -> List[str]:
        """
        Routes to the correct feedback function based on the selected pose.
        """
        if not keypoints:
            return ["No person detected."]

        if selected_pose == "warrior_ii":
            return self.feedback_for_warrior_ii(keypoints)
        if selected_pose == "tree_pose":
            return self.feedback_for_tree_pose(keypoints)
        if selected_pose == "downward_dog":
            return self.feedback_for_downward_dog(keypoints)

        return ["Please select a pose (1, 2, or 3)."]

    def feedback_for_warrior_ii(self, keypoints: List[Dict]) -> List[str]:
        """Provides corrective feedback for Warrior II."""
        feedback = []
        # Keypoints for left side of the body
        shoulder = [keypoints[11]['x'], keypoints[11]['y']]
        elbow = [keypoints[13]['x'], keypoints[13]['y']]
        wrist = [keypoints[15]['x'], keypoints[15]['y']]
        hip = [keypoints[23]['x'], keypoints[23]['y']]
        knee = [keypoints[25]['x'], keypoints[25]['y']]
        ankle = [keypoints[27]['x'], keypoints[27]['y']]
        
        # 1. Check arm straightness
        arm_angle = calculate_angle(shoulder, elbow, wrist)
        if arm_angle < 160:
            feedback.append("Straighten your arms.")
        
        # 2. Check front leg bend
        leg_angle = calculate_angle(hip, knee, ankle)
        if leg_angle > 110:
            feedback.append("Bend your front knee more.")
        elif leg_angle < 80:
            feedback.append("Ease the bend in your front knee.")
            
        if not feedback:
            feedback.append("Great form!")
            
        return feedback

    def feedback_for_tree_pose(self, keypoints: List[Dict]) -> List[str]:
        """Provides corrective feedback for Tree Pose."""
        feedback = []
        # Standing leg (left)
        hip = [keypoints[23]['x'], keypoints[23]['y']]
        knee = [keypoints[25]['x'], keypoints[25]['y']]
        ankle = [keypoints[27]['x'], keypoints[27]['y']]
        
        # Raised foot (right)
        raised_ankle = [keypoints[28]['x'], keypoints[28]['y']]
        
        # 1. Check standing leg
        standing_leg_angle = calculate_angle(hip, knee, ankle)
        if standing_leg_angle < 160:
            feedback.append("Keep your standing leg straight.")
            
        # 2. Check torso alignment (simple check: are shoulders over hips?)
        if abs(keypoints[11]['x'] - keypoints[23]['x']) > 50:
             feedback.append("Engage your core to straighten your torso.")

        if not feedback:
            feedback.append("Excellent balance!")
            
        return feedback

    def feedback_for_downward_dog(self, keypoints: List[Dict]) -> List[str]:
        """Provides corrective feedback for Downward Dog."""
        feedback = []
        shoulder = [keypoints[11]['x'], keypoints[11]['y']]
        hip = [keypoints[23]['x'], keypoints[23]['y']]
        knee = [keypoints[25]['x'], keypoints[25]['y']]
        ankle = [keypoints[27]['x'], keypoints[27]['y']]
        
        # 1. Check for straight back (inverted V)
        hip_angle = calculate_angle(shoulder, hip, knee)
        if hip_angle > 110:
            feedback.append("Lift your hips higher to form a V-shape.")
        
        # 2. Check for straight legs
        leg_angle = calculate_angle(hip, knee, ankle)
        if leg_angle < 150:
            feedback.append("Straighten your legs; press heels down.")
        
        if not feedback:
            feedback.append("Beautiful Downward Dog!")

        return feedback