# 🦅 Bird Eye View Transformation (OpenCV)

A simple **perspective transformation tool** built with Python and OpenCV that converts a selected region of an image into a **top-down (bird’s eye) view** using mouse clicks.

---

## 🚀 Features

* 🖱 Select 4 points with mouse clicks
* 🔄 Automatic perspective transformation
* 📐 Converts angled surfaces to flat view
* 🧠 Uses homography matrix
* ⚡ Instant output preview
* 🖥 Real-time display

---

## 📦 Requirements

Create a file named **requirements.txt**

```
opencv-python
numpy
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ How to Run

Clone repository:

```
git clone https://github.com/Ranit537/Bird-Eye-View-Transformation-OpenCV.git
cd Bird-Eye-View-Transformation-OpenCV
```

Run program:

```
python main1.py
```

---

## 🎮 How To Use

1. Program opens image window
2. Click **4 points** on image
3. After 4th click → transformed output appears
4. Close window to exit

📌 Click points in this order:

```
Top-Left → Top-Right → Bottom-Left → Bottom-Right
```

---

## 📁 Project Structure

```
Bird-Eye-View-Transformation-OpenCV/
│
├── main.py
├── image.jpg
├── README.md
└── requirements.txt
```

---

## 🧠 How It Works

The transformation pipeline:

1. Load image
2. Capture mouse click coordinates
3. Store 4 selected points
4. Define destination rectangle
5. Compute perspective matrix
6. Apply warp transformation
7. Display transformed image

---

## 🛠 Troubleshooting

**Image not loading**

* Check image filename path
* Ensure image is inside project folder

**Clicks not registering**

* Make sure image window is active before clicking

**Module not found**

```
pip install opencv-python numpy
```

---

## 📜 License

MIT License — free to use, modify, and distribute.

---

## 👨‍💻 Author

**Ranit537**
GitHub: https://github.com/Ranit537

---

⭐ Star this repo if you found it helpful!
