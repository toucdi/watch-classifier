# Sample Images

This directory contains sample images for testing the classifier.

## How to Use

1. Add some test images to this directory
2. Run the classifier on one of them:

```bash
python classify_image.py sample_images/your_image.jpg
```

## Suggested Image Types

- **Images with watches**: photos of wristwatches, wall clocks, smartwatches, etc.
- **Images without watches**: photos of other object categories to test the model's discriminative capability

## Supported Formats

The classifier supports the following image formats:
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- Other formats supported by PIL/Pillow
