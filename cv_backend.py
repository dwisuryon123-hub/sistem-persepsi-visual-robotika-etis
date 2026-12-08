import cv2
import numpy as np
import pandas as pd
import time
from ultralytics import YOLO

class VisualRoboticsBackend:
    def __init__(self, model_path="yolov8n.pt"):
        # Memuat model Deep Learning (Object Detection)
        self.model = YOLO(model_path)

    def blur_head_region(self, image_bgr, box_coords):
        """
        Aturan Emas Tata Kelola Data: Anonimisasi Wajib (Privacy-by-Design).
        Mem-blur area kepala (35% bagian atas bounding box manusia) secara otomatis.
        """
        x1, y1, x2, y2 = box_coords
        head_y2 = y1 + int((y2 - y1) * 0.35)
        
        # Pastikan koordinat berada dalam batas dimensi gambar
        h_img, w_img = image_bgr.shape[:2]
        x1, y1 = max(0, x1), max(0, y1)
        x2, head_y2 = min(w_img, x2), min(h_img, head_y2)

        if x2 > x1 and head_y2 > y1:
            roi = image_bgr[y1:head_y2, x1:x2]
            roi_blurred = cv2.GaussianBlur(roi, (51, 51), 30)
            image_bgr[y1:head_y2, x1:x2] = roi_blurred

    def map_robotics_action(self, class_name, confidence):
        """
        Simulasi Skenario Praktis: Robot Pemilah Sampah & Keselamatan Manusia.
        """
        if class_name == "person":
            return "🚨 EMERGENCY STOP (Manusia Terdeteksi di Zona Kerja)"
        
        if confidence < 0.60:
            return "⚠️ Tahan & Tinjau Manual (Low Confidence)"

        plastik_metal = ["bottle", "cup", "wine glass", "fork", "knife", "spoon", "bowl"]
        organik_kertas = ["banana", "apple", "orange", "book", "cell phone"]

        if class_name in plastik_metal:
            return "🤖 Lengan Robot -> Jalur A (Daur Ulang/Anorganik)"
        elif class_name in organik_kertas:
            return "🤖 Lengan Robot -> Jalur B (Organik/Kertas)"
        else:
            return "➡️ Jalur C (Inspeksi Umum)"

    def process_image(self, image_rgb, conf_threshold=0.5, enable_privacy=True, enable_denoise=False):
        start_time = time.time()
        img_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

        if enable_denoise:
            img_bgr = cv2.GaussianBlur(img_bgr, (3, 3), 0)

        results = self.model.predict(source=img_bgr, conf=conf_threshold, verbose=False)[0]

        annotated_bgr = img_bgr.copy()
        records = []
        emergency_triggered = False
        faces_blurred = 0

        for box in results.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            conf = float(box.conf[0])
            cls_id = int(box.cls[0])
            class_name = self.model.names[cls_id]

            # Terapkan Privacy-by-Design jika objek adalah manusia
            if class_name == "person" and enable_privacy:
                self.blur_head_region(annotated_bgr, (x1, y1, x2, y2))
                faces_blurred += 1

            action = self.map_robotics_action(class_name, conf)
            if "EMERGENCY STOP" in action:
                emergency_triggered = True
                box_color = (0, 0, 255)
            elif "Low Confidence" in action:
                box_color = (0, 165, 255)
            else:
                box_color = (0, 200, 0)

            label_text = f"{class_name} ({conf:.2f})"
            cv2.rectangle(annotated_bgr, (x1, y1), (x2, y2), box_color, 2)
            cv2.putText(
                annotated_bgr, label_text, (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2
            )

            records.append({
                "Objek Terdeteksi": class_name,
                "Confidence Score": round(conf, 3),
                "Koordinat (x1,y1,x2,y2)": f"({x1}, {y1}, {x2}, {y2})",
                "Keputusan Aktuator / Etika": action
            })

        latency_ms = (time.time() - start_time) * 1000
        fps = 1000 / latency_ms if latency_ms > 0 else 0

        annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)
        df_results = pd.DataFrame(records)

        operational_metrics = {
            "latency_ms": round(latency_ms, 1),
            "fps": round(fps, 1),
            "total_objects": len(records),
            "faces_blurred": faces_blurred,
            "emergency_triggered": emergency_triggered
        }

        return annotated_rgb, df_results, operational_metrics