import socket
import sys      # Import sys to read line command arguments

SERVER_IP = "127.0.0.1" # Server IP address (localhost)
SERVER_PORT = 23456     # Server port number

def main():

    """Check if filename is passed as command line argument"""
    if len(sys.argv) >= 2:
        fname = sys.argv[1]     # Use filename from command line
    else:
        fname = input("Enter file name (alice.txt / fruits.txt / Lorem.txt): ").strip()
    
    """Open to read input tect file"""
    with open(fname, "r", encoding = "utf-8")as f:
        text = f.read()
    data = text.encode("utf-8")         # Convert text to bytes

    """Create TCP socket"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    print(f"Connecting to {SERVER_IP}: {SERVER_PORT}...")
    sock.connect((SERVER_IP, SERVER_PORT))      #Connect to server

    sock.sendall(data)      # Send file content to server

    sock.shutdown(socket.SHUT_WR)      # Show that client finished sending date

    print("File sent. Waiting for server response....")

    """Recieved filename returned by server"""
    reply = sock.recv(4096).decode("utf-8", errors = "replace" )
    print("Server saved as:", reply)

    sock.close()        # Close connection

if __name__ == "__main__":
    main()                  #Run client program