"""Runs the banking API on a free local port for the duration of the tests."""
import os
import threading

from werkzeug.serving import make_server

from bank_app import app


def pytest_configure(config):
    server = make_server("127.0.0.1", 0, app, threaded=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    os.environ["BANK_API_URL"] = f"http://127.0.0.1:{server.server_port}/api"
    config._bank_server = server


def pytest_unconfigure(config):
    server = getattr(config, "_bank_server", None)
    if server:
        server.shutdown()
