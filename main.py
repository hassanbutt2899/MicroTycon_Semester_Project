"""Run this file to open MicroTycoon in your browser."""
import base64
import io
import json
import webbrowser
from datetime import date
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
import matplotlib
matplotlib.use('Agg')
from AllHandler import AllHandler
from Taking_Data_From_User import taking_data_from_user
from graph_viewer import draw_graph

ROOT = Path(__file__).resolve().parent


def calculate(payload):
    time, breakout, money, data = taking_data_from_user(payload)

    handler = AllHandler(time, breakout, money, data)
    result = handler.run()

    year = date.today().year + 1
    buffer = io.BytesIO()

    draw_graph(
        result['schedule'],
        data,
        time,
        start_year=year,
        output_file=buffer
    )

    result['graph'] = base64.b64encode(buffer.getvalue()).decode('ascii')

    result['plan_start_year'] = year

    return result


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ('/', '/MicroTycoon_Software.html'):
            self.send_error(404)
            return
        page = (ROOT / 'MicroTycoon_Software.html').read_bytes()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def do_POST(self):
        if self.path != '/calculate':
            self.send_error(404)
            return
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 100000:
                raise ValueError('Invalid request size.')
            result = calculate(json.loads(self.rfile.read(size)))
            status = 200
        except (ValueError, TypeError, KeyError, RuntimeError) as exc:
            result, status = {'error': str(exc)}, 400
        except Exception as exc:
            print('Calculation error:', exc)
            result, status = {'error': 'Calculation failed. Check the Python terminal.'}, 500
        raw = json.dumps(result, allow_nan=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


def main():
    with HTTPServer(('127.0.0.1', 0), RequestHandler) as server:
        url = f'http://127.0.0.1:{server.server_port}/'
        print('MicroTycoon:', url, '\nPress Ctrl+C to stop.')
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('\nMicroTycoon closed.')


if __name__ == '__main__':
    main()
