from flask import Flask, render_template, request, url_for, redirect
import os

# Directory ensuring
current_file_directory = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_file_directory)
print("Current Working Directory:", os.getcwd())

app = Flask(__name__)

@app.route('/')
def start():
    return render_template('base.html')    


if __name__ == '__main__':
    app.run(debug=True,  port=5000)

