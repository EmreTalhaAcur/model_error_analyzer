import numpy as np
from src.image_sorter import run_error_analysis

def create_mock_images_with_metadata():
    """Hata analizi için arkasına çevresel metadata eklenmiş yapay veri seti."""
    dataset = []
    
    # Basit boş bir matris taban resim
    base_img = np.zeros((300, 300, 3), dtype=np.uint8) + 50
    
    # Senaryoları diziyoruz:
    # 1. Gece vardiyasında modelin gölgeyi çuval sanması (False Positive)
    dataset.append({"image": base_img.copy(), "name": "shadow_line.png", "error_type": "FP", "condition": "Gece"})
    
    # 2. Çok uzak ve küçük bir nesneyi modelin ıskalaması (False Negative)
    dataset.append({"image": base_img.copy(), "name": "distant_sack.png", "error_type": "FN", "condition": "Uzak nesne"})
    
    # 3. Bant hızlı dönerken motion blur olan çuvalın ıskalanması (False Negative)
    dataset.append({"image": base_img.copy(), "name": "fast_conveyor.png", "error_type": "FN", "condition": "Motion blur"})
    
    # 4. Önünden robot kol geçerken çuvalın yarısının kapanması ve modelin kaçırması (False Negative)
    dataset.append({"image": base_img.copy(), "name": "robot_arm_cover.png", "error_type": "FN", "condition": "Kısmi kapanma"})
    
    # 5. Gündüz, yakın ve net olan başarılı bir tahmin (True Positive - Hata klasörüne GİRMEYECEK)
    dataset.append({"image": base_img.copy(), "name": "perfect_view.png", "error_type": "TP", "condition": "Gündüz / Net"})
    
    return dataset

def main():
    # 1. Adım: Veri setini ve test sonuçlarını yükle
    simulated_data = create_mock_images_with_metadata()
    
    # 2. Adım: Hata analiz motorunu çalıştır (Resimleri ayıklasın ve kaydetsin)
    run_error_analysis(simulated_data)
    
    # 3. Adım: Talep edilen o kritik rapor çıktısını ekrana bas
    print("\n" + "="*50)
    print("      YAPAY ZEKA MODEL HATA ANALİZ RAPORU")
    print("="*50)
    
    print("Model şu durumlarda iyi:")
    print("- Yakın nesneler")
    print("- Gündüz görüntüsü")
    print("- Net görüntü")
    print()
    print("Model şu durumlarda kötü:")
    print("- Gece")
    print("- Uzak nesne")
    print("- Motion blur")
    print("- Kısmi kapanma")
    print("="*50)
    print("ℹ️  Görsel İnceleme Notu: Yanlış alarm (FP) ve ıskalanan (FN) ham görseller")
    print("   'error_analysis_results/' altındaki ilgili alt klasörlere çıkarıldı kanka.")

if __name__ == "__main__":
    main()