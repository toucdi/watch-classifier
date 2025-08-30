#!/usr/bin/env python3
"""
Script per addestrare il classificatore di orologi.

Questo script carica il dataset, crea un modello CNN e lo addestra per
classificare immagini contenenti orologi vs immagini senza orologi.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau

# Configurazione
IMG_HEIGHT = 224
IMG_WIDTH = 224
BATCH_SIZE = 32
EPOCHS = 50
LEARNING_RATE = 0.001

# Percorsi
TRAIN_DIR = 'dataset/train'
TEST_DIR = 'dataset/test'
MODEL_SAVE_PATH = 'model/watch_classifier.h5'

def create_data_generators():
    """
    Crea i generatori di dati per training e validation con data augmentation.
    """
    # Data augmentation per il training
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        shear_range=0.2,
        fill_mode='nearest',
        validation_split=0.2  # 20% per validation
    )
    
    # Solo rescaling per i dati di test
    test_datagen = ImageDataGenerator(rescale=1./255)
    
    # Generatore per training
    train_generator = train_datagen.flow_from_directory(
        TRAIN_DIR,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='binary',
        subset='training'
    )
    
    # Generatore per validation
    validation_generator = train_datagen.flow_from_directory(
        TRAIN_DIR,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='binary',
        subset='validation'
    )
    
    # Generatore per test
    test_generator = test_datagen.flow_from_directory(
        TEST_DIR,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='binary',
        shuffle=False
    )
    
    return train_generator, validation_generator, test_generator

def create_model():
    """
    Crea il modello CNN per la classificazione.
    """
    model = keras.Sequential([
        # Primo blocco convoluzionale
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
        layers.BatchNormalization(),
        layers.MaxPooling2D(2, 2),
        layers.Dropout(0.25),
        
        # Secondo blocco convoluzionale
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D(2, 2),
        layers.Dropout(0.25),
        
        # Terzo blocco convoluzionale
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D(2, 2),
        layers.Dropout(0.25),
        
        # Quarto blocco convoluzionale
        layers.Conv2D(256, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D(2, 2),
        layers.Dropout(0.25),
        
        # Flattening e layers fully connected
        layers.Flatten(),
        layers.Dense(512, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        layers.Dense(256, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        
        # Output layer
        layers.Dense(1, activation='sigmoid')
    ])
    
    return model

def plot_training_history(history):
    """
    Visualizza la storia dell'addestramento.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Accuracy
    ax1.plot(history.history['accuracy'], label='Training Accuracy')
    ax1.plot(history.history['val_accuracy'], label='Validation Accuracy')
    ax1.set_title('Model Accuracy')
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Accuracy')
    ax1.legend()
    
    # Loss
    ax2.plot(history.history['loss'], label='Training Loss')
    ax2.plot(history.history['val_loss'], label='Validation Loss')
    ax2.set_title('Model Loss')
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Loss')
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('training_history.png')
    plt.show()

def evaluate_model(model, test_generator):
    """
    Valuta il modello sui dati di test e stampa metriche dettagliate.
    """
    # Predizioni
    test_generator.reset()
    predictions = model.predict(test_generator)
    y_pred = (predictions > 0.5).astype(int)
    y_true = test_generator.classes
    
    # Nomi delle classi
    class_names = list(test_generator.class_indices.keys())
    
    # Report di classificazione
    print("\n=== REPORT DI CLASSIFICAZIONE ===")
    print(classification_report(y_true, y_pred, target_names=class_names))
    
    # Matrice di confusione
    print("\n=== MATRICE DI CONFUSIONE ===")
    cm = confusion_matrix(y_true, y_pred)
    print(cm)
    
    # Accuracy finale
    test_accuracy = np.mean(y_pred == y_true)
    print(f"\nAccuracy sui dati di test: {test_accuracy:.4f}")
    
    return test_accuracy

def main():
    """
    Funzione principale per l'addestramento del modello.
    """
    print("=== WATCH CLASSIFIER TRAINING ===")
    print(f"TensorFlow version: {tf.__version__}")
    
    # Verifica la disponibilità di GPU
    gpus = tf.config.experimental.list_physical_devices('GPU')
    if gpus:
        print(f"GPU disponibili: {len(gpus)}")
        try:
            tf.config.experimental.set_memory_growth(gpus[0], True)
        except RuntimeError as e:
            print(e)
    else:
        print("Nessuna GPU disponibile, utilizzo CPU")
    
    # Verifica esistenza directory
    if not os.path.exists(TRAIN_DIR):
        print(f"Errore: Directory {TRAIN_DIR} non trovata!")
        print("Assicurati di aver organizzato il dataset correttamente.")
        return
    
    if not os.path.exists(TEST_DIR):
        print(f"Errore: Directory {TEST_DIR} non trovata!")
        print("Assicurati di aver organizzato il dataset correttamente.")
        return
    
    # Crea directory model se non esiste
    os.makedirs('model', exist_ok=True)
    
    print("\n1. Caricamento del dataset...")
    train_gen, val_gen, test_gen = create_data_generators()
    
    print(f"Immagini di training: {train_gen.samples}")
    print(f"Immagini di validation: {val_gen.samples}")
    print(f"Immagini di test: {test_gen.samples}")
    print(f"Classi trovate: {list(train_gen.class_indices.keys())}")
    
    print("\n2. Creazione del modello...")
    model = create_model()
    
    # Compila il modello
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=LEARNING_RATE),
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    
    # Mostra architettura del modello
    model.summary()
    
    print("\n3. Configurazione callbacks...")
    callbacks = [
        ModelCheckpoint(
            MODEL_SAVE_PATH,
            monitor='val_accuracy',
            save_best_only=True,
            mode='max',
            verbose=1
        ),
        EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.2,
            patience=5,
            min_lr=1e-7,
            verbose=1
        )
    ]
    
    print("\n4. Inizio addestramento...")
    history = model.fit(
        train_gen,
        steps_per_epoch=train_gen.samples // BATCH_SIZE,
        epochs=EPOCHS,
        validation_data=val_gen,
        validation_steps=val_gen.samples // BATCH_SIZE,
        callbacks=callbacks,
        verbose=1
    )
    
    print("\n5. Visualizzazione risultati addestramento...")
    plot_training_history(history)
    
    print("\n6. Caricamento del miglior modello e valutazione finale...")
    best_model = keras.models.load_model(MODEL_SAVE_PATH)
    final_accuracy = evaluate_model(best_model, test_gen)
    
    print(f"\n=== ADDESTRAMENTO COMPLETATO ===")
    print(f"Modello salvato in: {MODEL_SAVE_PATH}")
    print(f"Accuracy finale sui dati di test: {final_accuracy:.4f}")

if __name__ == "__main__":
    main()
