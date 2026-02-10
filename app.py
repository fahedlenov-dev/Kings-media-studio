import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/process_ai', methods=['POST'])
def process_ai():
    # استقبال الرابط أو الفيديو المرفوع
    source_link = request.form.get('source_url')
    user_msg = request.form.get('chat_msg')
    uploaded_file = request.files.get('video_file')
    
    response_msg = "Kings Media Engine: "
    if source_link:
        response_msg += f"تم تحليل الستايل من الرابط {source_link}. "
    if uploaded_file:
        response_msg += f"تم استلام فيديو الاستوديو: {uploaded_file.filename}. "
    if user_msg:
        response_msg += f"جاري تطبيق أوامرك: ({user_msg}) بذكاء Gemini."
        
    return jsonify({"status": "success", "message": response_msg})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=os.environ.get("PORT", 10000))
