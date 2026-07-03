import argparse
import socket
import sys
from pathlib import Path

import uvicorn


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.settings import CONFIG  # noqa: E402


def port_is_available(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind((host, port))
        except OSError:
            return False

    return True


def find_free_port(host):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind((host, 0))
        return sock.getsockname()[1]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Run the Solar Sentinel FastAPI backend."
    )
    parser.add_argument(
        "--host",
        default=CONFIG["api"]["host"],
        help="Host to bind. Defaults to config.yaml api.host.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=CONFIG["api"]["port"],
        help="Port to bind. Defaults to config.yaml api.port.",
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable Uvicorn auto-reload for development.",
    )
    parser.add_argument(
        "--no-auto-port",
        action="store_true",
        help="Fail instead of selecting another port when the requested port is unavailable.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    port = args.port

    if not port_is_available(args.host, port):
        if args.no_auto_port:
            raise SystemExit(
                f"Port {port} is not available on {args.host}. "
                "Choose another port with --port."
            )

        fallback_port = find_free_port(args.host)
        print(
            f"Port {port} is not available on {args.host}; "
            f"using free port {fallback_port} instead."
        )
        port = fallback_port

    print(f"Solar Sentinel API: http://{args.host}:{port}")

    uvicorn.run(
        "backend.app:app",
        host=args.host,
        port=port,
        reload=args.reload,
        app_dir=str(PROJECT_ROOT),
    )


if __name__ == "__main__":
    main()
