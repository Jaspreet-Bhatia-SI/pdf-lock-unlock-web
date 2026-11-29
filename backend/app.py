from flask import Flask, request, send_file, send_from_directory, render_template, jsonify
from pypdf import PdfReader, PdfWriter
import io
import os

frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../frontend'))
app = Flask(__name__, 
            template_folder=os.path.join(frontend_dir, 'templates'),
            static_folder=os.path.join(frontend_dir, 'static'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory(app.static_folder, 'sitemap.xml', mimetype='application/xml')

@app.route('/llms.txt')
def llms_txt():
    return send_from_directory(app.static_folder, 'llms.txt', mimetype='text/plain')

@app.route('/robots.txt')
def robots_txt():
    return send_from_directory(app.static_folder, 'robots.txt', mimetype='text/plain')

@app.route('/api/lock', methods=['POST'])
def lock_pdf():
    if 'file' not in request.files or 'password' not in request.form:
        return jsonify({"error": "Missing file or password"}), 400
    
    file = request.files['file']
    password = request.form['password']
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    try:
        reader = PdfReader(file)
        writer = PdfWriter()
        writer.append(reader)
        writer.encrypt(password)
        
        output_stream = io.BytesIO()
        writer.write(output_stream)
        output_stream.seek(0)
        
        return send_file(
            output_stream,
            as_attachment=True,
            download_name=f"locked_{file.filename}",
            mimetype="application/pdf"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/unlock', methods=['POST'])
def unlock_pdf():
    if 'file' not in request.files or 'password' not in request.form:
        return jsonify({"error": "Missing file or password"}), 400
    
    file = request.files['file']
    password = request.form['password']
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    try:
        reader = PdfReader(file)
        if not reader.is_encrypted:
            return jsonify({"error": "PDF is not encrypted"}), 400
            
        success = reader.decrypt(password)
        if not success:
            return jsonify({"error": "Incorrect password"}), 401
            
        writer = PdfWriter()
        writer.append(reader)
        
        output_stream = io.BytesIO()
        writer.write(output_stream)
        output_stream.seek(0)
        
        return send_file(
            output_stream,
            as_attachment=True,
            download_name=f"unlocked_{file.filename}",
            mimetype="application/pdf"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)