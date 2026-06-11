#!/usr/bin/env python3
from agrimind.edge_layer import EdgeServer


def main():
    server = EdgeServer(host="0.0.0.0", port=5000)
    server.start()


if __name__ == "__main__":
    main()
