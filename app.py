import matplotlib
matplotlib.use('Agg')

from flask import Flask, render_template, send_file
import pandas as pd
import matplotlib.pyplot as plt
import io

app = Flask(__name__)

df = pd.read_csv("movies.csv")


def generate_image(fig):
    img = io.BytesIO()
    fig.tight_layout()
    fig.savefig(img, format='png')
    img.seek(0)
    plt.close(fig)   # VERY IMPORTANT
    return img


@app.route("/")
def home():
    return render_template("analytics.html")


# ✅ Chart 1 – Movies per Year
@app.route("/chart1")
def chart1():
    data = df.groupby("year").size()

    fig, ax = plt.subplots()
    ax.plot(data.index, data.values, marker='o')
    ax.set_title("Movies per Year")

    return send_file(generate_image(fig), mimetype='image/png')


# ✅ Chart 2 – Average Rating
@app.route("/chart2")
def chart2():
    data = df.groupby("year")["rating"].mean()

    fig, ax = plt.subplots()
    ax.plot(data.index, data.values, marker='o')
    ax.set_title("Average Rating")

    return send_file(generate_image(fig), mimetype='image/png')


# ✅ Chart 3 – Genre Pie
@app.route("/chart3")
def chart3():
    data = df["genre"].value_counts()

    fig, ax = plt.subplots()
    ax.pie(data.values, labels=data.index, autopct='%1.1f%%')
    ax.set_title("Genre Distribution")

    return send_file(generate_image(fig), mimetype='image/png')


# ✅ Chart 4 – Rating Histogram
@app.route("/chart4")
def chart4():
    fig, ax = plt.subplots()
    ax.hist(df["rating"], bins=5)
    ax.set_title("Ratings Distribution")

    return send_file(generate_image(fig), mimetype='image/png')


if __name__ == "__main__":
    app.run(debug=True)