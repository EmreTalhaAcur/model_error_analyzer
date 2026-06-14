import os

# Hatalı tahmin edilen görsellerin toplanacağı ana dizinler
BASE_OUTPUT_DIR = "error_analysis_results"
FP_DIR = os.path.join(BASE_OUTPUT_DIR, "false_positives")
FN_DIR = os.path.join(BASE_OUTPUT_DIR, "false_negatives")