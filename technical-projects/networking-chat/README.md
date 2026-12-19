# Networking Chat

A client-server chat app using Python sockets over TCP. It covers the basics: creating a socket, binding, listening, accepting a connection, and passing messages back and forth.

## Running it

```bash
python server.py   # listens on port 5000
python client.py   # enter the server's IP and port when prompted
```

Type `quit` to end the chat.

## Limitations

- Handles one client at a time
- Messages are sent in plain text with no encryption
- Server and client take turns; neither side can send two messages in a row

**Tech:** Python, `socket`
