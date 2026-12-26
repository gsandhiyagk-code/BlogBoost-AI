from flask import Flask, jsonify, request
import json
import urllib.request
import urllib.error

app = Flask(__name__, static_folder=".", static_url_path="")


@app.route("/")
def home():
    return app.send_static_file("index.html")


@app.route("/api/status")
def status():
    return jsonify({
        "message": "BlogBoost AI API is working",
        "status": "success"
    })


@app.route("/api/generate", methods=["POST"])
def generate_blog():
    data = request.get_json(silent=True) or {}
    topic = str(data.get("topic", "")).strip()

    if not topic:
        return jsonify({"error": "Please enter a blog topic"}), 400

    if len(topic) > 200:
        return jsonify({"error": "Topic is too long"}), 400

    prompt = f"""
Write an informative, original blog article about: {topic}

Include:
1. An engaging title
2. An introduction
3. Three informative sections with headings
4. Practical examples
5. A conclusion

Use clear, beginner-friendly English.
Avoid inventing facts or statistics.
"""

    payload = json.dumps({
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": 700
        }
    }).encode("utf-8")

    try:
        ai_request = urllib.request.Request(
            "http://127.0.0.1:11434/api/generate",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(ai_request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        blog = result.get("response", "").strip()

        if not blog:
            return jsonify({"error": "AI returned an empty response"}), 502

        return jsonify({"blog": blog})

    except urllib.error.URLError:
        return jsonify({
            "error": "Cannot connect to Ollama. Make sure Ollama is running."
        }), 503

    except Exception:
        return jsonify({
            "error": "AI generation failed. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)