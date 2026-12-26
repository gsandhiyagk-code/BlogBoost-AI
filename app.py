from flask import Flask, jsonify, request

app = Flask(__name__, static_folder=".", static_url_path="")


@app.route("/")
def home():
    return app.send_static_file("index.html")


@app.route("/api/status")
def status():
    return jsonify({
        "message": "BlogBoost API is working",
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

    blog = f"""
{topic}

Introduction:
{topic} is an interesting topic worth exploring.
In this article, we will discuss its importance and applications.

Benefits of {topic}:
1. Helps improve knowledge.
2. Provides useful information.
3. Creates opportunities for learning.

Practical Tips:
1. Research the topic carefully.
2. Use reliable sources.
3. Organize your ideas with clear headings.

Conclusion:
Understanding {topic} can help readers learn more about
its importance and practical applications.
"""

    return jsonify({"blog": blog})


if __name__ == "__main__":
    app.run(debug=True, port=5000)