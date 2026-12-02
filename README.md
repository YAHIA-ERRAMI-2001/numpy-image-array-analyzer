# NumPy Image Array Analyzer

## 🚀 The Master Project: AI Industrial Vision Inspector
This repository is **Phase 1** of my 6-month roadmap to build a professional AI Industrial Vision Inspector for my Master's degree portfolio. 

The final system will use Deep Learning (PyTorch, PatchCore, YOLO) and Software Engineering (FastAPI, SQLite, Streamlit) to detect visual defects in manufactured products using the MVTec AD dataset.

## 📌 About This Repository
Before feeding images to an AI model, we must understand how computers see them. Images are simply 3D NumPy arrays (Height x Width x Color Channels). 

This repository serves as proof of my foundational knowledge in NumPy and image array manipulation. It simulates the exact preprocessing pipeline required for industrial computer vision.

## 🧠 Concepts Demonstrated
- **Array Creation & Attributes:** Understanding shapes, dimensions, and sizes.
- **Data Types (`uint8` vs `float32`):** Proving why image math must be done in `float32` to prevent the `uint8` overflow trap (where 250 + 10 becomes 4).
- **Safe Image Brightening:** Using `astype(np.int32)` and `np.clip()` to brighten images without data corruption.
- **Min-Max Normalization:** Stretching image contrast to a 0.0 to 1.0 range, which is required for AI models.
- **Image Slicing:** Extracting "Regions of Interest" (cropping).
- **Statistical Analysis:** Calculating `min`, `max`, `mean`, and `std` to determine image contrast and brightness.

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/numpy-image-array-analyzer.git
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the script:
   ```bash
   python analyzer.py
   ```

## 🔮 Next Steps
Moving on to **Week 2: Pandas** to analyze the MVTec AD dataset (CSV parsing, data filtering, and grouping).