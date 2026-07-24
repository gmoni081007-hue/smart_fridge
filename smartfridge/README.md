# Smart Refrigerator Assistant

A Flask-based web application that uses YOLOv8 to detect food items from uploaded fridge images and stores them in a SQLite inventory.

## Features
- Upload an image of fridge contents
- Detect food items with YOLOv8
- Store detected items in SQLite
- Track expiry dates and show remaining days
- Recommend simple recipes based on inventory

## Project Structure
- app.py: Main Flask app
- utils/detector.py: Food detection logic
- utils/inventory_manager.py: SQLite inventory management
- utils/expiry.py: Expiry date helpers
- utils/recipe.py: Recipe recommendations
- templates/: HTML pages
- static/: CSS and uploaded images

## Setup
1. Install Python dependencies:
   pip install -r requirements.txt
2. Run the application:
   python app.py
3. Open http://127.0.0.1:5000

## Notes
The default YOLO model file is expected at models/yolo8n.pt. If it is unavailable, the app will try to use the Ultralytics default model.
