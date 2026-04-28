# Python Socket Web Server

This project is a simple HTTP web server built completely from scratch using Python's `socket` module.

The goal of this project is not to build a production server, but to understand:

- How TCP sockets work
- What bind, listen, accept actually do
- How browsers communicate with servers
- How HTTP requests and responses are structured
- Role of IP, ports, and client ephemeral ports
- Why `\r\n` is required in HTTP headers
- How multiple clients connect to a server

No frameworks. No libraries. Just raw sockets.