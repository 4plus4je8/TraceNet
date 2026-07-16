import subprocess
import socket
import whois


#functions
def ping():
    target = input("Target > ")

    result = subprocess.run(
        ["ping", "-c", "4", target],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("Host is reachable")
    else:
        print("Host is unreachable")

def dns_lookup():
    try:
        hostname = input("Target > ")
        ip = socket.gethostbyname(hostname)
        print("=========================")
        print(f"Host name ---> {hostname}")
        print(f"IP address ---> {ip}")
        print("=========================")

    except:
        print("Could not resolve host name")

def portscan():
    target = input("Enter target > ")

    startport = int(input("Enter start port > "))
    endport = int(input("Enter end port > "))
    
        
    for port in range(startport, endport):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        try:
            s.connect((target, port))
            print(f"{port} open")
        except:
            pass
    s.close()
           
def whois_lookup():
    try:
        domain = input("Enter domain > ")

        info = whois.whois(domain)

        print("=====================================================")
        print(f"Domain ---> {info.domain_name}")
        print(f"Registrar ---> {info.registrar}")
        print(f"Creation date ---> {info.creation_date}")
        print(f"Expiration date ---> {info.expiration_date}")
        print("=====================================================")
    except:
        print("Could not retrieve WHOSIS information")

def reverse_dns_lookup():
    try:
        ip = input("Enter IP > ")
        hostname = socket.gethostbyaddr(ip)[0]
        print("==================")
        print(f"== IP --> {ip} ==")
        print(f"== Hostname --> {hostname} ==")
    except Exception as e:
        print(f"Error: {e}")
        



def menu():
        while True:
            
            print("Options:")
            print("1. Ping")
            print("2. DNS Lookup")
            print("3. Port scanner")
            print("4. Whois Lookup")
            print("5. Exit")
            opt = int(input("Select option > "))
        

            if opt == 1:
                ping()
            elif opt== 2:
                dns_lookup()
            elif opt == 3:
                portscan()
            elif opt == 4:
                whois_lookup()
            elif opt== 5:
                print("Exit selected")
                break
            else:
                print("Invalid Option")
        

menu()