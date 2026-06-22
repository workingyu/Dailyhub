from flask import Flask, render_template
from deep_translator import GoogleTranslator
from news import get_tech_news, get_world_news
from exchange import get_rates
from weather import get_weather
translator = GoogleTranslator(
    source="en",
    target="zh-CN"
)

app = Flask(__name__)

world_news = get_world_news()

rates = get_rates()


@app.route("/")
def home():

    weather = get_weather()

    tech_news = get_tech_news()

    return render_template(
        "index.html",
        weather=weather,
        tech_news=tech_news,
        world_news=world_news,
        rates=rates
)


if __name__ == "__main__":
    app.run(debug=True)