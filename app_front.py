from flask import Flask, render_template


class FlaskApp:
    def __init__(self):
        self.app = Flask(__name__)
        self._setup_routes()

    def _setup_routes(self):
        self.app.add_url_rule('/', view_func=self.hello)

    def hello(self):
        return render_template('index.html')

    def run(self, host='0.0.0.0', port=5000, debug=True):
        self.app.run(host=host, port=port, debug=debug)


if __name__ == '__main__':
    server = FlaskApp()
    server.run()