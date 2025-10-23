from flask import Flask, render_template
from datetime import datetime


class FlaskApp:
    def __init__(self):
        self.app = Flask(__name__)
        self._setup_routes()

    def _setup_routes(self):
        self.app.add_url_rule('/', view_func=self.hello)
        self.app.add_url_rule('/info', view_func=self.info)

    def hello(self):
        return render_template('index.html')

    def info(self):
        server_message = "Это данные, сгенерированные на Python-сервере."
        server_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        return render_template('info.html',
                               message=server_message,
                               current_time=server_time)

    def run(self, host='0.0.0.0', port=5000, debug=True):
        self.app.run(host=host, port=port, debug=debug)


if __name__ == '__main__':
    server = FlaskApp()
    server.run()
