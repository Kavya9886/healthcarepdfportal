

from flask import Flask, request, send_from_directory, jsonify
from flask_cors import CORS
import mysql.connector
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# MySQL Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',             
   'password': 'root', 
    'database': 'healthcare'
}

# --- Upload a file ---
@app.route('/documents/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part in request'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file and file.filename.endswith('.pdf'):
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        filesize = os.path.getsize(filepath)
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO documents (filename, filepath, filesize, created_at)
            VALUES (%s, %s, %s, %s)
        """, (file.filename, filepath, filesize, created_at))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'message': 'Upload successful'}), 201

    return jsonify({'error': 'Only PDF files are allowed'}), 400

# --- List all documents ---
@app.route('/documents', methods=['GET'])
def list_documents():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT id, filename, filesize, created_at FROM documents")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'filename': row[1],
            'filesize': row[2],
            'created_at': row[3].strftime('%Y-%m-%d %H:%M:%S')
        })
    return jsonify(result)

# --- Download a document ---
@app.route('/documents/<int:file_id>', methods=['GET'])
def download_document(file_id):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT filename FROM documents WHERE id = %s", (file_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    if row:
        return send_from_directory(UPLOAD_FOLDER, row[0], as_attachment=True)
    return jsonify({'error': 'File not found'}), 404

# --- Delete a document ---
@app.route('/documents/<int:file_id>', methods=['DELETE'])
def delete_document(file_id):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT filepath FROM documents WHERE id = %s", (file_id,))
    row = cursor.fetchone()
    if row:
        filepath = row[0]
        if os.path.exists(filepath):
            os.remove(filepath)
        cursor.execute("DELETE FROM documents WHERE id = %s", (file_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'message': 'File deleted'})

    cursor.close()
    conn.close()
    return jsonify({'error': 'File not found'}), 404

# --- Default route ---
@app.route('/')
def index():
    return "Flask backend is running..."

if __name__ == '__main__':
    app.run(debug=True)