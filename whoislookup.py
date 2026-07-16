import whois

domain = input("Enter domain > ")

info = whois.whois(domain)

print("=====================================================")
print(f"Domain ---> {info.domain_name}")
print(f"Registrar ---> {info.registrar}")
print(f"Creation date ---> {info.creation_date}")
print(f"Expiration date --->{info.expiration_date}")
print("=====================================================")