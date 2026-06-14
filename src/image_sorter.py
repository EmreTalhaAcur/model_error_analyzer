import os
import cv2
from src.config import FP_DIR, FN_DIR

def run_error_analysis(simulated_dataset):
    """Görselleri analiz eder, FP ve FN durumlarına göre ayırıp klasörler."""
    # Klasörleri otomatik oluştur
    os.makedirs(FP_DIR, exist_ok=True)
    os.makedirs(FN_DIR, exist_ok=True)
    
    # Hata durumlarında tetiklenen çevre koşullarını saymak için sayaçlar
    condition_logs = {
        "FP": [],
        "FN": []
    }
    
    for item in simulated_dataset:
        img = item["image"]
        img_name = item["name"]
        error_type = item["error_type"]  # "FP", "FN" veya "TP"
        condition = item["condition"]    # "gece", "motion_blur", "uzak", "kısmi_kapanma" vb.
        
        if error_type == "FP":
            # False Positive: Olmayan nesneye var dedi (Yanlış Alarm)
            save_path = os.path.join(FP_DIR, f"fp_{img_name}")
            cv2.imwrite(save_path, img)
            condition_logs["FP"].append(condition)
            
        elif error_type == "FN":
            # False Negative: Olan nesneyi ıskaladı (Kaçırdı)
            save_path = os.path.join(FN_DIR, f"fn_{img_name}")
            cv2.imwrite(save_path, img)
            condition_logs["FN"].append(condition)
            
    return condition_logs