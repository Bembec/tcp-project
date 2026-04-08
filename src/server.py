import socket
from datetime import datetime

HOST = "localhost"               # server runs directly on my system thats why i use localhost
PORT = 23456                     # port number server listens to(my chpoice from 10000 t0 60000)    
BACKLOG = 7                      # Max number of que for clients connection
STUDENT_ID = "22114282"          # my student number
LOG_FILE = f"{STUDENT_ID}-serverLOG.txt" # log file name and format

def recv_all(conn, bufsize = 4096):

    """date sent by client will be recieved here by server untill closes"""

    chunks = []                  # byte chunks will be stored on this list

    while True:

        part = conn.recv(bufsize)   #recieve data from client

        if not part:                # it closes if theres no data
            break

        chunks.append(part)         #update recieved data
    return b"".join(chunks)         #combine all chunks into one byte strings

def page_print(text, lines_per_page = 25):
    """here when the server recices the long text, this comand helps to print it page by page and wait for space key"""
    
    lines = text.splitlines()       # split text into individual lines
    for i in range(0, len(lines), lines_per_page):
        print("\n".join(lines[i:i + lines_per_page]))   # prints one page and if more than one exit
        if i + lines_per_page < len(lines):
            while True:
                s = input("Press SPACE then Enter to continue: ")
                if s.startswith(" "):       # Continue only when space bar is clicked
                    break

def make_filename(client_ip):
    """Generate filename using client IP and current timestamp"""
    
    safe_ip = client_ip.replace(".", "-")   # Replace dots with hyphens
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") # Current date and time format to be generated
    return f"{safe_ip}_{ts}.txt"            # Combine into files

def main():
    """Create TCP socket"""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) # Helps to reuse address when program already started

    s.bind((HOST, PORT))        # Bind socket to host and port
    s.listen(BACKLOG)           # Start listening to incoming connections
    print(f"Server listening on port {PORT}....")
    print(f"server listening on {HOST}:{PORT}")

    """Infinte loop to serve multiple clients sequentially"""
    while True:
        conn, addr = s.accept()     # Accepts clients connection
        print (f"Connection from {addr[0]}")        # Extract IP and port
        client_ip, client_port = addr[0], addr[1]
        print(f"\nConnected: {client_ip}:{client_port}")

        try:

            """Recieve full message from client"""
            data = recv_all(conn)
            text = data.decode("utf-8", errors = "replace")
            print("\nRecieved Message:\n")
            print(text)         # display message

            """Generate filename based on client ip and time"""
            saved_name = make_filename(client_ip)

            """Save recieved message to file"""
            with open(saved_name, "w", encoding = "utf-8") as f:
                f.write(text)

                print(f"\nSaved as {saved_name}")


                """count number of characters in message"""
                char_count = len(text)

                """Append filename and character count to log file"""
                with open(LOG_FILE, "a", encoding = "utf-8") as log:
                    log.write(f"{saved_name} {char_count}\n")

            conn.sendall(saved_name.encode("utf-8"))        # Send generated filename back to client

        except Exception as e:
            print("server error:", e)       #Print any runtime error

        finally:
            conn.close()                    # Close client connection
            print("Connection closed.")

if __name__ == "__main__":
    main()                          # Run main function