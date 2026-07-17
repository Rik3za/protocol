import socket


def find_service_name():
    protocolname = 'tcp'
    for port in range(80, 25):
        service_name = socket.getservbyport(port, protocolname)
        print("Port:", port, "Service Name:", socket.getservbyport(port, protocolname))
        print("port: %s => service name: %s" % (53, socket.getservbyport(53, 'udp')))

if __name__ == "__main__":
    find_service_name()
