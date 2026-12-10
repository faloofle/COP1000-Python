Multithreaded Client/Server Message Application

The application is a chat system where multiple clients can send messages to the
server

server.py is the main host that listens for incoming clients and handles the
messages it recieves

client.py is the client that connects to the server and sends messages to it

The server waits for the connection, while the client is the one actively making 
the connection. Messages move between the two by becoming data and traveling
across the network between the two.

Usually a program can only do one thing at a time, but with multithreading,
multiple things can happen at once. So more than one person can use the chatbox
at once

You start the server script, then the client script, then run the subprocces and
time code box. Type in a response and it will respond back

Some python concepts I used were network connections, threads, multithreading,
exceptions

I tested by connecting to the server succesfully, and then connecting two clients
at once succesfuilly as well. By using quit i can disconnect cleanly without any
issues. I can also send multiple messages without fail. There are suitable
exceptions for errors inside the code. 
