import json
import logging


class JsonLogger(logging.Handler):

    def __init__(self, filename) -> None:
        super().__init__()
        self.filename = filename
        try:
            with open(filename, 'r') as f:
                self.logs = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.logs = []

    def emit(self, record: dict) -> None:
        log_entry = {
            'timestamp': record["timestamp"],
            'city': record["city"],
            'file_path': record["file_path"]
        }
        self.logs.append(log_entry)

        with open(self.filename, 'w') as f:
            f.write(json.dumps(self.logs, indent=2))
