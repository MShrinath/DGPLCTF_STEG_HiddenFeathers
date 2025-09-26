from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/hummingbird')
def hummingbird():
    return render_template('hummingbird.html')

@app.route('/peacock')
def peacock():
    return render_template('peacock.html')

@app.route('/eagle')
def eagle():
    return render_template('eagle.html')

if __name__ == '__main__':
    app.run()
