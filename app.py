import socket


def find_service_name():
    protocolname = 'tcp'
    for port in range(20, 81):
        try:
            service_name = socket.getservbyport(port, protocolname)
        except OSError:
            service_name = 'unknown'

        print("Port:", port, "Service Name:", service_name)

        try:
            dns_service = socket.getservbyport(53, 'udp')
        except OSError:
            dns_service = 'unknown'

        print("port: %s => service name: %s" % (53, dns_service))


def convert_integer():
    data = 1234
    print("Original: %s => long host byte order: %s => long network byte order: %s" % (data, socket.ntohl(data), socket.htonl(data)))
    print("Original: %s => short host byte order: %s => short network byte order: %s" % (data, socket.ntohs(data), socket.htons(data)))
    
def test_socket_timeout():
    try:
        url = input("Enter a URL: ").strip()
    except EOFError:
        print("No URL entered")
        return

    if not url:
        print("No URL entered")
        return

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Set a timeout of 100 seconds
    try:
        host = socket.gethostbyname(url)
        s.connect((host, 80))
        print("Connection successful")
        print("default socket timeout:", s.gettimeout())
        s.settimeout(100) 
        print("Current timeout:", s.gettimeout())
    except socket.timeout:
        print("Connection timed out")
    except socket.gaierror as e:
        print("Could not resolve host:", e)
    except Exception as e:
        print("An error occurred:", e)
    finally:
        s.close()

if __name__ == "__main__":
    find_service_name()
    convert_integer()
    test_socket_timeout()
    