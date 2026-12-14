'''
The ipaddress module is a built-in Python module used to work with IPv4 and IPv6 addresses and networks.
 It can be used to validate IP addresses, identify IP versions, check private addresses, and perform network-related operations.
'''
import ipaddress
# create an Ip Address
ip=ipaddress.ip_address("192.168.1.10")



# we can address that is ipv4 or ipv6

ip=ipaddress.ip_address("192.168.1.10")
print(ip.version)  # version --> 4
ip = ipaddress.ip_address("2001:db8::1")
print(ip.version)  # verasion --> 6



# we can validate the ipaddress


ip=input("Enter ip address :")
try:
    res=ipaddress.ip_address(ip)
    print("valid ip address")
except ValueError:
    print("invalid")
# 300.500.1.10-->invalid bcz An IPv4 number cannot be greater than 255


# We Can Check Whether an IP Address is private or not it return True/False
ip=ipaddress.ip_address("192.168.1.10") 
print(ip.is_private)# TRUE


# we can create Network
import ipaddress
network = ipaddress.ip_network("192.168.1.0/24")
print(network)

# number of Address
import ipaddress
network = ipaddress.ip_network("192.168.1.0/24")
print(network.num_addresses)