# 🤝 Contribuire al Watch Classifier

Grazie per il tuo interesse nel contribuire al progetto Watch Classifier! I contributi sono benvenuti e apprezzati.

## 🎯 Come Contribuire

### 🐛 Segnalare Bug

Se trovi un bug, per favore:

1. **Controlla** se il bug è già stato segnalato nelle [Issues](https://github.com/tuousername/watch-classifier/issues)
2. **Crea una nuova issue** con:
   - Titolo descrittivo
   - Passi per riprodurre il bug
   - Comportamento atteso vs comportamento attuale
   - Screenshot (se applicable)
   - Informazioni sul sistema (OS, Python version, etc.)

### 💡 Proporre Nuove Funzionalità

Per proporre nuove funzionalità:

1. **Apri una issue** con label "enhancement"
2. **Descrivi** la funzionalità in dettaglio
3. **Spiega** perché sarebbe utile
4. **Considera** l'impatto sulle prestazioni

### 🔧 Contribuire con Codice

#### Prerequisites

- Python 3.8+
- Git
- Account GitHub

#### Setup Locale

```bash
# 1. Fork del repository su GitHub

# 2. Clona il tuo fork
git clone https://github.com/tuousername/watch-classifier.git
cd watch-classifier

# 3. Aggiungi il repository originale come remote
git remote add upstream https://github.com/originalowner/watch-classifier.git

# 4. Crea un virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# 5. Installa dipendenze
pip install -r requirements.txt

# 6. Testa che tutto funzioni
python demo.py quick
```

#### Workflow per Contributi

1. **Crea un branch** per la tua feature:
   ```bash
   git checkout -b feature/nome-della-feature
   ```

2. **Sviluppa** la funzionalità:
   - Scrivi codice pulito e ben documentato
   - Aggiungi test se necessario
   - Segui le convenzioni di naming

3. **Testa** le modifiche:
   ```bash
   # Test basic
   python demo.py
   
   # Test classificazione
   python classify_image.py sample_images/test_watch.jpg
   
   # Se hai modificato il training
   python train_watch_classifier.py
   ```

4. **Commit** le modifiche:
   ```bash
   git add .
   git commit -m "feat: descrizione della feature"
   ```

5. **Push** del branch:
   ```bash
   git push origin feature/nome-della-feature
   ```

6. **Crea una Pull Request** su GitHub

## 📝 Convenzioni di Codice

### 🐍 Python Style

- **PEP 8** per lo stile del codice
- **Docstrings** per tutte le funzioni pubbliche
- **Type hints** dove possibile
- **Nomi descrittivi** per variabili e funzioni

```python
def preprocess_image(image_path: str) -> tuple[np.ndarray, bool]:
    """
    Preprocessa un'immagine per la classificazione.
    
    Args:
        image_path: Percorso dell'immagine da preprocessare
        
    Returns:
        tuple: (processed_image, success_flag)
    """
    # Implementazione...
```

### 📁 Struttura File

- **Scripts principali** nella root del progetto
- **Utilities** in una cartella `utils/` se necessario
- **Test** in una cartella `tests/`
- **Documentazione** aggiornata

### 💾 Commit Messages

Usa il formato [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` nuova funzionalità
- `fix:` correzione bug
- `docs:` aggiornamenti documentazione
- `style:` modifiche di stile (non funzionali)
- `refactor:` refactoring del codice
- `test:` aggiunta o modifica test
- `chore:` task di manutenzione

Esempi:
```
feat: add TensorFlow Lite conversion script
fix: resolve memory leak in image preprocessing
docs: update README with new installation steps
```

## 🎯 Aree di Contributo

### 🚀 Performance

- Ottimizzazioni del modello
- Algoritmi di preprocessing più veloci
- Riduzione memoria utilizzata
- Parallelizzazione

### 📊 Funzionalità

- Nuove architetture di modelli
- Supporto per nuovi formati immagine
- Batch processing
- Web interface
- API REST

### 📱 Mobile/Edge

- Ottimizzazioni per dispositivi mobili
- Supporto per altri framework (CoreML, ONNX)
- Quantization avanzata
- Edge computing

### 🔧 Developer Experience

- Migliori script di setup
- Container Docker
- CI/CD pipeline
- Automated testing

### 📚 Documentazione

- Tutorial aggiuntivi
- Esempi d'uso
- Video guide
- Traduzioni

## 🧪 Testing

### Test Manuali

Prima di inviare una PR, testa:

```bash
# Demo completo
python demo.py

# Benchmark
python demo.py benchmark

# Classificazione singola
python classify_image.py sample_images/test_watch.jpg

# Training (se hai modificato il training)
python train_watch_classifier.py
```

### Test Automatici

Se aggiungi test automatici:

```bash
# Struttura test
tests/
├── test_preprocessing.py
├── test_models.py
└── test_utils.py

# Esecuzione
python -m pytest tests/
```

## 📋 Checklist per Pull Request

Prima di inviare una PR, assicurati che:

- [ ] Il codice segue le convenzioni di stile
- [ ] Tutte le funzioni hanno docstring
- [ ] I test esistenti passano
- [ ] Hai testato manualmente le modifiche
- [ ] La documentazione è aggiornata
- [ ] Il commit message segue le convenzioni
- [ ] La PR ha una descrizione chiara

## 🎉 Riconoscimenti

I contributori saranno riconosciuti in:

- README.md nella sezione Contributors
- Release notes per contributi significativi
- Issue/PR mentions per ringraziamenti

## 📞 Hai Domande?

- 💬 **Issues**: [GitHub Issues](https://github.com/tuousername/watch-classifier/issues)
- 📧 **Email**: tua.email@example.com
- 🐙 **Discussioni**: [GitHub Discussions](https://github.com/tuousername/watch-classifier/discussions)

## 📄 Code of Conduct

### I Nostri Valori

- **Rispetto**: Tratta tutti con cortesia e rispetto
- **Inclusività**: Benvenuti contributori di ogni background
- **Collaborazione**: Lavoriamo insieme verso obiettivi comuni
- **Apprendimento**: Condividiamo conoscenza e impariamo insieme

### Comportamenti Inaccettabili

- Linguaggio offensivo o discriminatorio
- Attacchi personali o trolling
- Spam o contenuti inappropriati
- Violazione della privacy altrui

### Enforcement

Comportamenti inaccettabili possono risultare in:

1. Warning formale
2. Blocco temporaneo
3. Ban permanente

Per segnalazioni: tua.email@example.com

---

**Grazie per contribuire al Watch Classifier! 🙏**

Ogni contributo, grande o piccolo, è prezioso per migliorare il progetto. ⭐
