from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary storage (acts like database)
data = []

@app.route('/')
def home():
    return render_template("index.html", results=None)


@app.route('/search', methods=['POST'])
def search():
    category = request.form.get('category')

    if not category:
        return render_template("index.html", results=[])

    results = [item for item in data if item['category'].lower() == category.lower()]

    return render_template("index.html", results=results)


@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    category = request.form.get('category')
    description = request.form.get('description')

    if title and category and description:
        data.append({
            "title": title,
            "category": category,
            "description": description
        })

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)