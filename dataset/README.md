# Dataset per il Watch Classifier

Questa directory contiene il dataset organizzato per l'addestramento e il test del modello.

## Struttura

```
dataset/
├── train/                 # Dati per addestramento (80% del dataset)
│   ├── watch/            # Immagini contenenti orologi
│   └── no_watch/         # Immagini senza orologi
└── test/                  # Dati per test finale (20% del dataset)
    ├── watch/            # Immagini contenenti orologi
    └── no_watch/         # Immagini senza orologi
```

## Come organizzare i dati

1. **Raccogli le immagini**: Trova immagini di orologi e immagini senza orologi
2. **Dividi il dataset**: ~80% per training, ~20% per test
3. **Organizza nelle cartelle**:
   - Metti le immagini con orologi nelle cartelle `watch/`
   - Metti le immagini senza orologi nelle cartelle `no_watch/`

## Raccomandazioni

### Dimensioni del dataset
- **Minimo**: 200-500 immagini per classe
- **Raccomandato**: 1000+ immagini per classe
- **Ideale**: 5000+ immagini per classe

### Qualità delle immagini
- Risoluzione minima: 224x224 pixel (verranno ridimensionate automaticamente)
- Varie angolazioni e condizioni di illuminazione
- Diversi tipi di orologi (analogici, digitali, smartwatch, orologi da parete, ecc.)
- Per "no_watch": varie categorie di oggetti (non solo accessori)

### Bilanciamento
- Cerca di mantenere un numero simile di immagini per entrambe le classi
- Il sistema di data augmentation aiuterà ad aumentare la varietà

## Formati supportati

- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- Altri formati supportati da TensorFlow

## Note

- Durante l'addestramento, il 20% dei dati di training verrà automaticamente usato per validation
- Le immagini verranno automaticamente normalizzate e ridimensionate
- Il data augmentation verrà applicato automaticamente ai dati di training
