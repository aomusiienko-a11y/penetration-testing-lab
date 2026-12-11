from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


class InternalServer(BaseHTTPRequestHandler):

    def do_GET(self):
        logging.info(
            "REQUEST source=%s path=%s",
            self.client_address[0],
            self.path
        )

        if self.path == "/health":
            status = 200
            data = {"status": "running"}

        elif self.path == "/":
            status = 200
            data = {
                "service": "Internal Laboratory Server",
                "environment": "educational",
                "data": "synthetic"
            }

        else:
            status = 404
            data = {"error": "Not found"}

        body = json.dumps(data).encode()

        self.send_response(status)
        self.send_header(
            "Content-Type", "application/json"
        )
        self.send_header(
            "Content-Length", str(len(body))
        )
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    logging.info("INTERNAL_SERVER_STARTED")

    server = HTTPServer(
        ("0.0.0.0", 9090),
        InternalServer
    )

    server.serve_forever()
