import socket

host = input("Enter host > ")
startport = int(input("Enter start port > "))
endport = int(input("Enter end port > "))


for port in range(startport, endport):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        s.connect((host, port))
        print(f"{port} open")
    except:
        print(f"{port} closed")
    
    s.close
