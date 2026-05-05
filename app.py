from flask import Flask, render_template, request
from rembg import remove
from PIL import Image
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('home.html')
    
@app.route('/app')
def index():
    return render_template('index.html')

@app.route('/remove', methods=['POST'])
def remove_bg():
    file = request.files['image']
    
    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(OUTPUT_FOLDER, "output.png")

    file.save(input_path)

    input_img = Image.open(input_path)

    # Resize để chạy nhanh hơn
    input_img.thumbnail((800, 800))

    output = remove(input_img)
    output.save(output_path)

    return render_template(
        'index.html',
        input_image=input_path,
        output_image=output_path
    )

if __name__ == '__main__':
    app.run(debug=True)