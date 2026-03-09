import cv2

class CameraManager:
    def __init__(self):
        """
        Initializes the CameraManager with a default webcam.
        """
        self.cameras = {"Default Webcam": 0}  # Key: Friendly name, Value: index or URL

    def add_camera(self, name, url):
        """
        Adds a new camera to the manager.
        :param name: Friendly name for the camera (e.g., "Office Cam")
        :param url: Device index (int) or IP camera URL (str)
        """
        if name not in self.cameras:
            self.cameras[name] = url
            print(f"[INFO] Camera '{name}' added with URL/index: {url}")
        else:
            print(f"[WARNING] Camera '{name}' already exists. Skipping addition.")

    def remove_camera(self, name):
        """
        Removes a camera from the manager by its name.
        """
        if name in self.cameras and name != "Default Webcam":
            del self.cameras[name]
            print(f"[INFO] Camera '{name}' removed successfully.")
        else:
            print(f"[ERROR] Cannot remove camera '{name}'. It may not exist or is protected.")

    def get_camera(self, selection, width=None, height=None):
        """
        Returns a cv2.VideoCapture object for the selected camera.
        Optionally sets resolution.
        :param selection: Name of the camera
        :param width: Desired frame width (optional)
        :param height: Desired frame height (optional)
        :return: cv2.VideoCapture object or None if failed
        """
        if selection not in self.cameras:
            print(f"[ERROR] Camera '{selection}' not found in manager.")
            return None

        cam_source = self.cameras[selection]
        cap = cv2.VideoCapture(cam_source)

        if not cap.isOpened():
            print(f"[ERROR] Failed to open camera '{selection}' (source: {cam_source}).")
            cap.release()
            return None

        # Optional: Set resolution
        if width and height:
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        # Reduce latency for IP cameras
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        print(f"[INFO] Camera '{selection}' opened successfully.")
        return cap

    def get_camera_list(self):
        """
        Returns a list of all available camera names.
        """
        return list(self.cameras.keys())

    def test_camera(self, selection, timeout=5):
        """
        Tests if a camera can be opened and reads a frame.
        :param selection: Name of the camera
        :param timeout: Time in seconds to try reading
        :return: True if successful, False otherwise
        """
        if selection not in self.cameras:
            print(f"[ERROR] Camera '{selection}' not registered.")
            return False

        cam_source = self.cameras[selection]
        print(f"[INFO] Testing camera '{selection}' (source: {cam_source})...")
        cap = cv2.VideoCapture(cam_source)

        if not cap.isOpened():
            print(f"[ERROR] Cannot open camera '{selection}'.")
            cap.release()
            return False

        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Low latency
        success, frame = cap.read()
        cap.release()

        if success and frame is not None:
            print(f"[SUCCESS] Camera '{selection}' is working properly.")
            return True
        else:
            print(f"[ERROR] Failed to read a frame from camera '{selection}'.")
            return False

    def scan_usb_cameras(self, max_index=5):
        """
        Auto-detect connected USB webcams up to max_index.
        :param max_index: Maximum device index to check
        """
        print("[INFO] Scanning for USB cameras...")
        for idx in range(max_index):
            cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)  # Use DirectShow backend for Windows
            if cap.isOpened():
                ret, _ = cap.read()
                if ret:
                    cam_name = f"USB Camera {idx}"
                    if cam_name not in self.cameras:
                        self.cameras[cam_name] = idx
                        print(f"[INFO] Found and added {cam_name}")
                cap.release()
        print("[INFO] USB camera scan completed.")
