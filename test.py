import cv2
import requests
import time

API_URL = "http://127.0.0.1:8000/analyze-pose"
POSES = {
    '1': 'warrior_ii',
    '2': 'tree_pose',
    '3': 'downward_dog'
}

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    selected_pose_key = '1' # Default to Warrior II

    while True:
        success, frame = cap.read()
        if not success:
            break
        
        frame = cv2.flip(frame, 1)
        
        # --- UI for Pose Selection ---
        key = cv2.waitKey(1) & 0xFF
        if ord('1') <= key <= ord('3'):
            selected_pose_key = chr(key)
        
        pose_name = POSES.get(selected_pose_key, "Unknown").replace("_", " ").title()
        cv2.putText(frame, f"Selected Pose: {pose_name}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        cv2.putText(frame, "Press 1, 2, or 3 to change pose", (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 1)

        # --- API Request ---
        _, img_encoded = cv2.imencode('.jpg', frame)
        files = {'file': ('image.jpg', img_encoded.tobytes(), 'image/jpeg')}
        data = {'selected_pose': POSES.get(selected_pose_key)}

        try:
            response = requests.post(API_URL, files=files, data=data, timeout=5)
            response.raise_for_status()
            
            api_data = response.json()
            keypoints = api_data.get("keypoints", [])
            feedback = api_data.get("feedback", [])

            # Draw keypoints
            for kp in keypoints:
                if kp.get('visibility', 0) > 0.5:
                    cv2.circle(frame, (int(kp['x']), int(kp['y'])), 5, (0, 255, 0), -1)
            
            # Display feedback
            y_offset = 90
            for msg in feedback:
                cv2.putText(frame, msg, (10, y_offset),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                y_offset += 30

        except requests.exceptions.RequestException:
            cv2.putText(frame, "API Connection Error", (10, 90),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        cv2.imshow('Yoga Pose Corrector', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()