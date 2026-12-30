"""二手書交易網站：PyTrack 展示用的小專案。"""
from io import BytesIO
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from flask import Flask, abort, render_template, request, send_file
from PIL import Image, ImageDraw
from unidecode import unidecode

app = Flask(__name__)
BOOKS = Path(__file__).parent / 'data' / 'books.csv'


def load_books():
    books = pd.read_csv(BOOKS)
    books['slug'] = [unidecode(t).strip().lower().replace(' ', '-') for t in books['title']]
    books['discount'] = np.round(books['price'] / books['original'] * 10, 1)
    return books


@app.get('/')
def index():
    books = load_books()
    subject = request.args.get('subject', '')
    shown = books[books['subject'] == subject] if subject else books
    return render_template('index.html', books=shown.to_dict('records'), subject=subject,
                           subjects=sorted(books['subject'].unique()),
                           average=int(shown['price'].mean()) if len(shown) else 0)


@app.get('/cover/<int:number>.png')
def cover(number):
    """用 Pillow 畫一張簡單的封面。"""
    if not 0 <= number < 360:
        abort(404)
    image = Image.new('RGB', (240, 150), f'hsl({number * 57 % 360}, 45%, 45%)')
    draw = ImageDraw.Draw(image)
    draw.rectangle((16, 16, 224, 134), outline='white', width=3)
    draw.line((40, 60, 200, 60), fill='white', width=6)
    draw.line((40, 84, 150, 84), fill='white', width=4)
    output = BytesIO()
    image.save(output, 'PNG')
    output.seek(0)
    return send_file(output, mimetype='image/png')


@app.get('/isbn/<isbn>')
def isbn(isbn):
    """用 requests 向 Open Library 查書名。"""
    if not isbn.isdigit() or len(isbn) not in (10, 13):
        abort(400)
    try:
        reply = requests.get(f'https://openlibrary.org/isbn/{isbn}.json', timeout=8)
        reply.raise_for_status()
        return {'isbn': isbn, 'title': reply.json().get('title')}
    except (requests.RequestException, ValueError):
        return {'error': '查不到這本書，或目前無法連線'}, 502


if __name__ == '__main__':
    app.run(port=5001)
