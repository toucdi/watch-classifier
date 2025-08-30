# 🕐 Watch Classifier

> Un classificatore di immagini ad alte prestazioni per riconoscere orologi utilizzando Deep Learning e TensorFlow

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![TensorFlow 2.10+](https://img.shields.io/badge/TensorFlow-2.10+-orange.svg)](https://tensorflow.org)

## 🎯 Caratteristiche

- **🚀 Alta Performance**: Accuracy del ~93-100% su dataset di test
- **⚡ Velocità Estrema**: Inferenza in soli 8ms con TensorFlow Lite
- **📱 Mobile-Ready**: Modello ottimizzato da 18.5MB (91.7% più piccolo)
- **🔧 Facile da Usare**: Scripts pronti per training e inferenza
- **📊 Monitoraggio Completo**: Grafici di training e metriche dettagliate

## 📊 Risultati del Modello

| Metrica | Modello Originale | TensorFlow Lite | Miglioramento |
|---------|-------------------|------------------|---------------|
| **Dimensioni** | 232.1 MB | 18.5 MB | 🎯 **91.7% più piccolo** |
| **Velocità** | ~172ms | ~8.3ms | 🚀 **15x più veloce** |
| **Accuracy** | ~93-100% | 93.3% | ✅ **Identica** |
| **Confidenza** | ~97% | 97.3% | ✅ **Identica** |

## 🚀 Quick Start

### 1. Installazione

```bash
# Clona il repository
git clone https://github.com/tuousername/watch-classifier.git
cd watch-classifier

# Installa le dipendenze
pip install -r requirements.txt
```

### 2. Test Immediato (con modello pre-addestrato)

```bash
# Test con modello TensorFlow Lite ottimizzato
python classify_image.py sample_images/test_watch.jpg

# Test multiplo
python classify_image.py sample_images/*.jpg
```

### 3. Training Personalizzato

```bash
# Organizza il tuo dataset in:
# dataset/train/watch/ e dataset/train/no_watch/
# dataset/test/watch/ e dataset/test/no_watch/

# Avvia il training
python train_watch_classifier.py
```

## 📁 Struttura del Progetto

```
watch-classifier/
├── 📄 README.md                    # Documentazione principale
├── 📄 requirements.txt             # Dipendenze Python
├── 📄 LICENSE                      # Licenza MIT
├── 📄 .gitignore                   # File Git ignore
│
├── 🐍 train_watch_classifier.py    # Script per training
├── 🐍 classify_image.py            # Script per classificazione
│
├── 📁 model/                       # Modelli addestrati
│   ├── 🤖 watch_classifier.h5      # Modello Keras (232MB)
│   └── 📱 watch_classifier.tflite  # Modello TFLite (18.5MB)
│
├── 📁 dataset/                     # Dataset per training
│   ├── 📁 train/
│   │   ├── 📁 watch/               # Immagini di orologi (training)
│   │   └── 📁 no_watch/            # Immagini senza orologi (training)
│   └── 📁 test/
│       ├── 📁 watch/               # Immagini di orologi (test)
│       └── 📁 no_watch/            # Immagini senza orologi (test)
│
└── 📁 sample_images/               # Immagini demo per test
    ├── 🖼️ test_watch.jpg
    ├── 🖼️ test_watch2.jpg
    ├── 🖼️ test_no_watch.jpg
    ├── 🖼️ test_no_watch2.jpg
    └── 🖼️ test_no_watch3.jpg
```

## 💡 Utilizzo Avanzato

### Script di Classificazione

```bash
# Singola immagine
python classify_image.py path/to/image.jpg

# Multiple immagini
python classify_image.py img1.jpg img2.jpg img3.jpg

# Con modello TensorFlow Lite (più veloce)
python classify_image.py sample_images/test_watch.jpg
```

### Parametri di Training Personalizzati

Modifica `train_watch_classifier.py` per:
- Cambiare architettura del modello
- Regolare hyperparametri
- Modificare data augmentation
- Aggiungere callbacks personalizzati

## 🔧 Architettura del Modello

```python
# CNN Ottimizzata per riconoscimento orologi
- Conv2D (32 filtri) + BatchNorm + MaxPooling + Dropout
- Conv2D (64 filtri) + BatchNorm + MaxPooling + Dropout  
- Conv2D (128 filtri) + BatchNorm + MaxPooling + Dropout
- Conv2D (256 filtri) + BatchNorm + MaxPooling + Dropout
- Flatten + Dense(512) + Dropout + Dense(1, sigmoid)

# Data Augmentation
- Rotazione casuale
- Zoom casuale
- Flip orizzontale
- Spostamenti casuali
```

## 📈 Monitoraggio Training

Il training genera automaticamente:
- 📊 **Grafici di loss e accuracy** salvati come immagini
- 🤖 **Model checkpoints** con best weights
- 📋 **Logs dettagliati** di ogni epoca
- 🛑 **Early stopping** per evitare overfitting

## 🎯 Performance Benchmark

### Test su Dataset Reale
- **Dataset**: 2055 immagini per classe (training) + 200 per classe (test)
- **Accuracy Training**: ~100%
- **Accuracy Test**: ~93-100%
- **Confidenza Media**: >97%
- **Falsi Positivi**: <1%

### Velocità di Inferenza
- **Hardware**: MacBook con Apple Silicon
- **Modello .h5**: ~172ms per immagine
- **Modello .tflite**: ~8ms per immagine (🚀 **15x più veloce**)

## 🔬 Ottimizzazioni Disponibili

### TensorFlow Lite (Incluso)
- ✅ Riduzione dimensioni del 91.7%
- ✅ Velocità aumentata del 93.5%
- ✅ Compatibile con mobile e edge devices

### Ottimizzazioni Future
- 🔄 **Transfer Learning** con MobileNetV2
- ⚡ **Model Pruning** per ulteriore riduzione
- 🎯 **Quantization** per dispositivi embedded

## 🤝 Contribuire

Contributi benvenuti! Per favore:

1. 🍴 Fork del repository
2. 🔧 Crea un branch per la feature (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit delle modifiche (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push del branch (`git push origin feature/AmazingFeature`)
5. 🔍 Apri una Pull Request

### Idee per Contributi
- 📸 Aggiungere nuove categorie di oggetti
- 🚀 Ottimizzazioni performance
- 📱 App mobile demo
- 🌐 Web interface
- 📊 Metrics e visualizzazioni avanzate

## 📋 Requisiti

- **Python**: 3.8+
- **TensorFlow**: 2.10+
- **RAM**: Minimo 8GB per training
- **Storage**: ~500MB per dataset completo
- **GPU**: Opzionale ma raccomandato per training

## 🐛 Troubleshooting

### Errori Comuni

**ImportError con tensorflow:**
```bash
pip install --upgrade tensorflow
```

**Errori di memoria durante training:**
- Riduci `batch_size` in `train_watch_classifier.py`
- Chiudi altre applicazioni pesanti

**Problemi con opencv-python su Apple Silicon:**
```bash
pip install --upgrade --force-reinstall opencv-python
```

## 📄 Licenza

Questo progetto è rilasciato sotto licenza MIT. Vedi il file [LICENSE](LICENSE) per i dettagli.

## 🌟 Riconoscimenti

- **TensorFlow Team** per l'eccellente framework
- **Keras Community** per la facilità d'uso
- **Open Source Community** per l'ispirazione

## 📞 Contatti

- 🐙 **GitHub**: [tuousername](https://github.com/tuousername)
- 📧 **Email**: tua.email@example.com
- 💬 **Issues**: [GitHub Issues](https://github.com/tuousername/watch-classifier/issues)

---

⭐ **Se questo progetto ti è utile, lascia una stella!** ⭐
