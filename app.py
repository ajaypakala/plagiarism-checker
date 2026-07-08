from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)


def vectorize(texts):
    return TfidfVectorizer().fit_transform(texts).toarray()


def similarity(doc1, doc2):
    return cosine_similarity([doc1, doc2])[0][1]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():

    uploaded_files = request.files.getlist("files")

    if len(uploaded_files) < 2:
        return render_template(
            "index.html",
            error="Please upload at least two text files."
        )

    filenames = []
    texts = []

    for file in uploaded_files:

        if file.filename.endswith(".txt"):

            filenames.append(file.filename)

            content = file.read().decode("utf-8")

            texts.append(content)

    vectors = vectorize(texts)

    results = []

    for i in range(len(vectors)):

        for j in range(i + 1, len(vectors)):

            score = similarity(vectors[i], vectors[j])

            results.append({

                "file1": filenames[i],

                "file2": filenames[j],

                "score": round(score * 100, 2)

            })

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)