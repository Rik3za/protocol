import socket


def find_service_name():
    protocolname = 'tcp'
    for port in range(80, 25):
        service_name = socket.getservbyport(port, protocolname)
        print("Port:", port, "Service Name:", socket.getservbyport(port, protocolname))
        print("port: %s => service name: %s" % (53, socket.getservbyport(53, 'udp')))
def convert_integer():
    data = 1234
    print("Original: %s => long host byte order: %s => long network byte order: %s" % (data, socket.ntohl(data), socket.htonl(data)))
    

if __name__ == "__main__":
    find_service_name()
    convert_integer()
    