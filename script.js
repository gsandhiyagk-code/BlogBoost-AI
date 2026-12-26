// Blog Generator connected to Flask
document.getElementById("generateBtn").addEventListener("click", async function () {

    const topic = document.getElementById("topic").value.trim();
    const output = document.getElementById("output");

    if (topic === "") {
        alert("Please enter a blog topic!");
        return;
    }

    output.textContent = "Generating blog...";

    try {
        const response = await fetch("/api/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ topic: topic })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Blog generation failed");
        }

        output.textContent = data.blog;

    } catch (error) {
        output.textContent = "Error: " + error.message;
    }
});


// SEO Analyzer
document.getElementById("analyzeBtn").addEventListener("click", function () {

    const content = document.getElementById("seoText").value.trim();

    if (content === "") {
        alert("Please enter blog content!");
        return;
    }

    const wordCount = content.split(/\s+/).length;

    const result = `
SEO Analysis Result

Word Count: ${wordCount}

${wordCount >= 300
    ? "✅ Good content length."
    : "⚠️ Try writing at least 300 words for a more detailed article."}

SEO Tips:
1. Use relevant keywords naturally.
2. Add clear headings.
3. Write an attractive title.
4. Include a meta description.
`;

    document.getElementById("seoResult").textContent = result;
});