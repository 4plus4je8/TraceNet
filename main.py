import subprocess
import socket
import whois
import requests

#functions
def ping():
    try:
        target = input("Target > ")

        result = subprocess.run(
            ["ping", "-c", "4", target],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print("==================")
            print("Host is reachable")
            print("==================")
        else:
            print("=====================")
            print("Host is unreachable")
            print("=====================")
    except Exception as e:
        print(f"Error: {e}")
        

def dns_lookup():
    try:
        hostname = input("Target > ")
        ip = socket.gethostbyname(hostname)
        print("=========================")
        print(f"Host name ---> {hostname}")
        print(f"IP address ---> {ip}")
        print("=========================")

    except Exception as e:
        print(f"Error: {e}")
        

def portscan():
    target = input("Enter target > ")
    try:
        startport = int(input("Enter start port > "))
        endport = int(input("Enter end port > "))
    except Exception as e:
        print(f"Error: {e}")
        return
        
    for port in range(startport, endport + 1):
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
    except Exception as e:
        print(f"Error: {e}")

def reverse_dns_lookup():
    try:
        ip = input("Enter IP > ")
        hostname = socket.gethostbyaddr(ip)[0]
        print("==================")
        print(f"== IP --> {ip} ==")
        print(f"== Hostname --> {hostname} ==")
        print("==================")
    except Exception as e:
        print(f"Error: {e}")
    
def https_headers():
    try:
        website = input("Enter website > ")
        response = requests.get(f"https://{website}",
        timeout=5
        )
        print("================================")
        print(f"Website ---> {website}")
        print(f"Status ---> {response.status_code} {response.reason}")
        print(f"Server ---> {response.headers.get('Server')}")
        print(f"Content type ---> {response.headers.get('Content-Type')}")
        print("================================")
    except Exception as e:
        print(f"Error: {e}")

def local_info():
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        

        print("========================")
        print(f"Hostname ---> {hostname}")
        print(f"IP Address ---> {local_ip}")
        print("========================")
    except Exception as e:
        print(f"Error: {e}")

def traceroute():
    try:
        target = input("Enter target > ")

        result = subprocess.run(
            ["traceroute", target],
            capture_output=True,
            text=True,
        )
        print("=======================")
        print(f"Traceroute ---> {target}")
        print("=======================")
        print(result.stdout)
    except Exception as e:
        print(f"Error: {e}")

def menu():
        while True:
            
            print("Options:")
            print("1. Ping")
            print("2. DNS Lookup")
            print("3. Port scanner")
            print("4. Whois Lookup")
            print("5. Reverse DNS Lookup")
            print("6. HTTPS Headers")
            print("7. Local info")
            print("8. Traceroute")
            print("9. Exit")
            
            try:
                opt = int(input("Select option > "))
            except:
                print("Invalid input")
                continue

            if opt == 1:
                ping()
            elif opt== 2:
                dns_lookup()
            elif opt == 3:
                portscan()
            elif opt == 4:
                whois_lookup()
            elif opt == 5:
                reverse_dns_lookup()
            elif opt == 6:
                https_headers()
            elif opt == 7:
                local_info()
            elif opt == 8:
                traceroute()
            elif opt== 9:
                print("Exit selected")
                break
            else:
                print("Invalid Option")
        

menu()