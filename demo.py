#!/usr/bin/env python3
"""
🎯 DEMO Script per Watch Classifier

Script dimostrativo per testare rapidamente il classificatore di orologi.
Mostra le prestazioni sia del modello originale che di quello TensorFlow Lite.

Uso:
    python demo.py                    # Demo completo con tutte le immagini di esempio
    python demo.py quick              # Demo veloce con una sola immagine
    python demo.py benchmark          # Benchmark performance tra modelli
"""

import os
import sys
import time
import numpy as np
from pathlib import Path

try:
    import tensorflow as tf
    from tensorflow import keras
    from PIL import Image
    import matplotlib.pyplot as plt
except ImportError as e:
    print(f"❌ Errore di importazione: {e}")
    print("🔧 Installa le dipendenze con: pip install -r requirements.txt")
    sys.exit(1)

# Configurazione
IMG_HEIGHT = 224
IMG_WIDTH = 224
MODEL_H5_PATH = 'model/watch_classifier.h5'
MODEL_TFLITE_PATH = 'model/watch_classifier.tflite'
SAMPLE_IMAGES_DIR = 'sample_images'

class WatchClassifierDemo:
    """Demo class per il Watch Classifier."""
    
    def __init__(self):
        """Inizializza il demo."""
        self.keras_model = None
        self.tflite_interpreter = None
        self.tflite_input_details = None
        self.tflite_output_details = None
        
    def load_models(self):
        """Carica entrambi i modelli."""
        print("🔄 Caricamento modelli...")
        
        # Carica modello Keras
        if os.path.exists(MODEL_H5_PATH):
            print(f"   📦 Caricando modello Keras da {MODEL_H5_PATH}...")
            self.keras_model = keras.models.load_model(MODEL_H5_PATH)
            print(f"   ✅ Modello Keras caricato ({os.path.getsize(MODEL_H5_PATH)/(1024*1024):.1f}MB)")
        else:
            print(f"   ⚠️  Modello Keras non trovato in {MODEL_H5_PATH}")
            
        # Carica modello TensorFlow Lite
        if os.path.exists(MODEL_TFLITE_PATH):
            print(f"   📱 Caricando modello TFLite da {MODEL_TFLITE_PATH}...")
            self.tflite_interpreter = tf.lite.Interpreter(model_path=MODEL_TFLITE_PATH)
            self.tflite_interpreter.allocate_tensors()
            self.tflite_input_details = self.tflite_interpreter.get_input_details()
            self.tflite_output_details = self.tflite_interpreter.get_output_details()
            print(f"   ✅ Modello TFLite caricato ({os.path.getsize(MODEL_TFLITE_PATH)/(1024*1024):.1f}MB)")
        else:
            print(f"   ⚠️  Modello TFLite non trovato in {MODEL_TFLITE_PATH}")
            
        if not self.keras_model and not self.tflite_interpreter:
            print("❌ Nessun modello trovato! Esegui prima il training.")
            sys.exit(1)
            
    def preprocess_image(self, image_path):
        """Preprocessa un'immagine per la predizione."""
        try:
            image = Image.open(image_path)
            if image.mode != 'RGB':
                image = image.convert('RGB')
            image = image.resize((IMG_WIDTH, IMG_HEIGHT))
            image_array = np.array(image, dtype=np.float32) / 255.0
            return np.expand_dims(image_array, axis=0), True
        except Exception as e:
            print(f"❌ Errore nel preprocessare {image_path}: {e}")
            return None, False
            
    def classify_with_keras(self, processed_image):
        """Classifica con il modello Keras."""
        if not self.keras_model:
            return None, None, None
            
        start_time = time.time()
        prediction = self.keras_model.predict(processed_image, verbose=0)[0][0]
        inference_time = time.time() - start_time
        
        if prediction > 0.5:
            result = 'watch'
            confidence = prediction
        else:
            result = 'no_watch'
            confidence = 1 - prediction
            
        return result, confidence, inference_time
        
    def classify_with_tflite(self, processed_image):
        """Classifica con il modello TensorFlow Lite."""
        if not self.tflite_interpreter:
            return None, None, None
            
        start_time = time.time()
        self.tflite_interpreter.set_tensor(self.tflite_input_details[0]['index'], processed_image)
        self.tflite_interpreter.invoke()
        prediction = self.tflite_interpreter.get_tensor(self.tflite_output_details[0]['index'])[0][0]
        inference_time = time.time() - start_time
        
        if prediction > 0.5:
            result = 'watch'
            confidence = prediction
        else:
            result = 'no_watch'
            confidence = 1 - prediction
            
        return result, confidence, inference_time
        
    def print_comparison_header(self):
        """Stampa l'header della tabella di confronto."""
        print("\n" + "="*100)
        print("🔍 CONFRONTO PRESTAZIONI MODELLI")
        print("="*100)
        print(f"{'Immagine':<25} | {'Keras Result':<12} | {'TFLite Result':<13} | {'Keras Time':<11} | {'TFLite Time':<12} | {'Match':<5}")
        print("-"*100)
        
    def print_comparison_row(self, filename, keras_result, tflite_result, keras_time, tflite_time):
        """Stampa una riga della tabella di confronto."""
        match = "✅" if keras_result and tflite_result and keras_result[0] == tflite_result[0] else "❌"
        
        keras_str = f"{keras_result[0]:<12}" if keras_result else "N/A"
        tflite_str = f"{tflite_result[0]:<13}" if tflite_result else "N/A"
        keras_time_str = f"{keras_time*1000:.1f}ms" if keras_time else "N/A"
        tflite_time_str = f"{tflite_time*1000:.1f}ms" if tflite_time else "N/A"
        
        print(f"{filename:<25} | {keras_str} | {tflite_str} | {keras_time_str:<11} | {tflite_time_str:<12} | {match:<5}")
        
    def run_quick_demo(self):
        """Esegue un demo veloce con una singola immagine."""
        print("🚀 QUICK DEMO - Test Veloce")
        
        # Trova la prima immagine disponibile
        test_image = None
        for img_name in ['test_watch.jpg', 'test_watch2.jpg', 'test_no_watch.jpg']:
            img_path = os.path.join(SAMPLE_IMAGES_DIR, img_name)
            if os.path.exists(img_path):
                test_image = img_path
                break
                
        if not test_image:
            print(f"❌ Nessuna immagine di test trovata in {SAMPLE_IMAGES_DIR}/")
            return
            
        print(f"📸 Testando: {test_image}")
        
        # Preprocessa
        processed_image, success = self.preprocess_image(test_image)
        if not success:
            return
            
        # Test con entrambi i modelli
        print("\n📊 Risultati:")
        
        if self.keras_model:
            result, confidence, inf_time = self.classify_with_keras(processed_image)
            print(f"   🟦 Keras:   {result:<10} | Confidenza: {confidence:.2%} | Tempo: {inf_time*1000:.1f}ms")
            
        if self.tflite_interpreter:
            result, confidence, inf_time = self.classify_with_tflite(processed_image)
            print(f"   🟩 TFLite:  {result:<10} | Confidenza: {confidence:.2%} | Tempo: {inf_time*1000:.1f}ms")
            
    def run_full_demo(self):
        """Esegue il demo completo con tutte le immagini."""
        print("🎯 DEMO COMPLETO - Test su tutte le immagini di esempio")
        
        # Trova tutte le immagini di test
        if not os.path.exists(SAMPLE_IMAGES_DIR):
            print(f"❌ Directory {SAMPLE_IMAGES_DIR} non trovata!")
            return
            
        image_files = [f for f in os.listdir(SAMPLE_IMAGES_DIR) 
                      if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
                      
        if not image_files:
            print(f"❌ Nessuna immagine trovata in {SAMPLE_IMAGES_DIR}/")
            return
            
        print(f"📸 Trovate {len(image_files)} immagini di test")
        
        # Test su tutte le immagini
        keras_total_time = 0
        tflite_total_time = 0
        
        self.print_comparison_header()
        
        for img_file in sorted(image_files):
            img_path = os.path.join(SAMPLE_IMAGES_DIR, img_file)
            
            # Preprocessa
            processed_image, success = self.preprocess_image(img_path)
            if not success:
                continue
                
            # Test con entrambi i modelli
            keras_result = self.classify_with_keras(processed_image)
            tflite_result = self.classify_with_tflite(processed_image)
            
            if keras_result[2]: keras_total_time += keras_result[2]
            if tflite_result[2]: tflite_total_time += tflite_result[2]
            
            self.print_comparison_row(
                img_file, keras_result, tflite_result, 
                keras_result[2], tflite_result[2]
            )
            
        # Statistiche finali
        print("-"*100)
        print(f"📊 STATISTICHE FINALI:")
        if self.keras_model:
            print(f"   🟦 Keras tempo totale:  {keras_total_time*1000:.1f}ms (media: {keras_total_time/len(image_files)*1000:.1f}ms)")
        if self.tflite_interpreter:
            print(f"   🟩 TFLite tempo totale: {tflite_total_time*1000:.1f}ms (media: {tflite_total_time/len(image_files)*1000:.1f}ms)")
            
        if keras_total_time > 0 and tflite_total_time > 0:
            speedup = keras_total_time / tflite_total_time
            print(f"   🚀 TFLite è {speedup:.1f}x più veloce!")
            
    def run_benchmark(self):
        """Esegue un benchmark dettagliato."""
        print("⚡ BENCHMARK - Test Performance Dettagliato")
        
        if not self.keras_model or not self.tflite_interpreter:
            print("❌ Servono entrambi i modelli per il benchmark!")
            return
            
        # Test con la prima immagine disponibile
        test_image = None
        for img_name in ['test_watch.jpg', 'test_watch2.jpg']:
            img_path = os.path.join(SAMPLE_IMAGES_DIR, img_name)
            if os.path.exists(img_path):
                test_image = img_path
                break
                
        if not test_image:
            print(f"❌ Nessuna immagine di test trovata!")
            return
            
        processed_image, success = self.preprocess_image(test_image)
        if not success:
            return
            
        # Warm-up runs
        print("🔥 Warm-up...")
        for _ in range(3):
            self.classify_with_keras(processed_image)
            self.classify_with_tflite(processed_image)
            
        # Benchmark runs
        num_runs = 50
        print(f"📊 Eseguendo {num_runs} iterazioni per il benchmark...")
        
        keras_times = []
        tflite_times = []
        
        for i in range(num_runs):
            # Test Keras
            _, _, keras_time = self.classify_with_keras(processed_image)
            keras_times.append(keras_time)
            
            # Test TFLite
            _, _, tflite_time = self.classify_with_tflite(processed_image)
            tflite_times.append(tflite_time)
            
            if (i + 1) % 10 == 0:
                print(f"   Completate {i + 1}/{num_runs} iterazioni...")
                
        # Analisi risultati
        keras_times = np.array(keras_times) * 1000  # Converti in ms
        tflite_times = np.array(tflite_times) * 1000
        
        print("\n" + "="*60)
        print("📈 RISULTATI BENCHMARK")
        print("="*60)
        print(f"{'Metrica':<20} | {'Keras (ms)':<12} | {'TFLite (ms)':<13} | {'Speedup':<8}")
        print("-"*60)
        print(f"{'Media':<20} | {np.mean(keras_times):<12.2f} | {np.mean(tflite_times):<13.2f} | {np.mean(keras_times)/np.mean(tflite_times):<8.1f}x")
        print(f"{'Mediana':<20} | {np.median(keras_times):<12.2f} | {np.median(tflite_times):<13.2f} | {np.median(keras_times)/np.median(tflite_times):<8.1f}x")
        print(f"{'Minimo':<20} | {np.min(keras_times):<12.2f} | {np.min(tflite_times):<13.2f} | {np.min(keras_times)/np.min(tflite_times):<8.1f}x")
        print(f"{'Massimo':<20} | {np.max(keras_times):<12.2f} | {np.max(tflite_times):<13.2f} | {np.max(keras_times)/np.max(tflite_times):<8.1f}x")
        print(f"{'Std Dev':<20} | {np.std(keras_times):<12.2f} | {np.std(tflite_times):<13.2f} | {'-':<8}")
        
        print("\n🏆 CONCLUSIONI:")
        avg_speedup = np.mean(keras_times) / np.mean(tflite_times)
        print(f"   TensorFlow Lite è mediamente {avg_speedup:.1f}x più veloce!")
        
        # Dimensioni modelli
        keras_size = os.path.getsize(MODEL_H5_PATH) / (1024*1024)
        tflite_size = os.path.getsize(MODEL_TFLITE_PATH) / (1024*1024)
        size_reduction = ((keras_size - tflite_size) / keras_size) * 100
        
        print(f"   Riduzione dimensioni: {size_reduction:.1f}% ({keras_size:.1f}MB → {tflite_size:.1f}MB)")

def print_banner():
    """Stampa il banner di avvio."""
    print("""
    🕐 ====================================== 🕐
          WATCH CLASSIFIER DEMO
    🕐 ====================================== 🕐
    
    🎯 Testare il classificatore di orologi
    ⚡ Confrontare prestazioni Keras vs TFLite
    📊 Benchmark dettagliati disponibili
    """)

def print_usage():
    """Stampa le istruzioni d'uso."""
    print("""
    📋 USO:
    
    python demo.py              # Demo completo
    python demo.py quick        # Test veloce
    python demo.py benchmark    # Benchmark performance
    python demo.py help         # Mostra questo aiuto
    """)

def main():
    """Funzione principale."""
    print_banner()
    
    # Controlla argomenti
    mode = 'full'  # Default
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
    if mode == 'help':
        print_usage()
        return
        
    # Inizializza demo
    demo = WatchClassifierDemo()
    
    try:
        demo.load_models()
        
        if mode == 'quick':
            demo.run_quick_demo()
        elif mode == 'benchmark':
            demo.run_benchmark()
        else:  # full demo
            demo.run_full_demo()
            
        print("\n✅ Demo completato!")
        print("⭐ Se il progetto ti piace, lascia una stella su GitHub!")
        
    except KeyboardInterrupt:
        print("\n\n🛑 Demo interrotto dall'utente.")
    except Exception as e:
        print(f"\n❌ Errore durante il demo: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
