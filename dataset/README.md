# Dataset for Watch Classifier

This directory contains the organized dataset for training and testing the model.

## Structure

```
dataset/
├── train/                 # Training data (80% of dataset)
│   ├── watch/            # Images containing watches
│   └── no_watch/         # Images without watches
└── test/                  # Test data (20% of dataset)
    ├── watch/            # Images containing watches
    └── no_watch/         # Images without watches
```

## How to Organize Your Data

1. **Collect images**: Find images of watches and images without watches
2. **Split the dataset**: ~80% for training, ~20% for testing
3. **Organize in folders**:
   - Put watch images in the `watch/` folders
   - Put non-watch images in the `no_watch/` folders

## Recommendations

### Dataset Size
- **Minimum**: 200-500 images per class
- **Recommended**: 1000+ images per class
- **Ideal**: 5000+ images per class

### Image Quality
- Minimum resolution: 224x224 pixels (will be automatically resized)
- Various angles and lighting conditions
- Different types of watches (analog, digital, smartwatch, wall clocks, etc.)
- For "no_watch": various object categories (not just accessories)

### Balance
- Try to maintain similar number of images for both classes
- Data augmentation system will help increase variety

## Supported Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- Other formats supported by TensorFlow

## Notes

- During training, 20% of training data will be automatically used for validation
- Images will be automatically normalized and resized
- Data augmentation will be automatically applied to training data
