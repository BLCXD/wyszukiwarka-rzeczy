from flask import Flask, render_template, request
from serpapi import GoogleSearch

app = Flask(__name__)

SERPAPI_KEY = "4fa87bfe304bbf32f31d01ddd2421bcf988d612650f1e29f508070ea1967e383"

SITES = [
    "www.scribd.com",
    "oceanofpdf.com",
    "z-lib.id"
]

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    query = ""

    if request.method == "POST":
        query = request.form["query"]

        site_query = " OR ".join([f"site:{s}" for s in SITES])
        full_query = f"{query} {site_query}"

        params = {
            "engine": "google",
            "q": full_query,
            "hl": "pl",
            "gl": "pl",
            "api_key": SERPAPI_KEY
        }

        search = GoogleSearch(params)
        data = search.get_dict()

        results = data.get("organic_results", [])

    return render_template("index.html", results=results, query=query)

if __name__ == "__main__":
    app.run(debug=True)
