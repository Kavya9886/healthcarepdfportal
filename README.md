Project Overview
This is a simple full-stack web application for uploading, listing, downloading, and deleting medical
documents (PDFs). It is designed for a healthcare platform to allow patients to manage their
medical files.

Features
1 Upload PDF documents
2 View uploaded files in a list
3 Download any uploaded file
4 Delete unnecessary documents
5 Store file metadata in a MySQL database
6 Files saved in a local 'uploads/' folder


Tech Stack
1 Frontend: HTML, CSS, JavaScript (Vanilla)
2 Backend: Python with Flask
3 Database: MySQL
4 Local File Storage: uploads/ folder


Setup Instructions
1 Install MySQL and create a database named `healthcare`.
2 Create a table `documents` with columns: id, filename, filepath, filesize, created_at.
3 Update `app.py` with your MySQL credentials.
4 Run `pip install flask flask-cors mysql-connector-python`.
5 Start the Flask backend with `python app.py`.
6 Open `index.html` in your browser to access the frontend.


API Examples (with curl)
Upload a file:
curl -F "file=@path/to/file.pdf" http://localhost:5000/documents/upload
List files:
curl http://localhost:5000/documents
Download file (id=1):
curl -O http://localhost:5000/documents/1
Delete file (id=1):
curl -X DELETE http://localhost:5000/documents/1