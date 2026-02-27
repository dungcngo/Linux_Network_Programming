# Introduction
Linux network programming deals with the interaction between using network interfaces. It enables interprocess communication (`IPC`), allowing data exchange between processes running on the same machine or on different machines connected over a network.

The foundation of Linux network programming lies in the use of sockets, a universal API designed for interprocess communication. Sockets originated from BSD Unix in 1983 and were later standardized by POSIX, making them a cornerstone of modern networking.

# Sockets
A socket is an endpoint for communication. Think of it as a door through which data flows in and out of a process. Processes use sockets to send and receive messages, enabling seamless `IPC`.

Sockets were initially designed to support two domains:
- **Unix Domain (Unix)**: Used for communication between processes within the same operating system.
- **Internet Domain (INET)**: Used for communication between processes on different systems connected via a TCP/IP network.

Unix domain sockets are used for `IPC` within the same operating system. They are faster than `INET` sockets because they don't require network protocol overhead. Instead of ID address, Unix domain sockets use file system paths for addressing.

`INET` domain sockets are used for communication between processes on different systems connected over a network. These sockets rely on the `TPC/IP` protocol stack, which ensures data integrity and delivery.

Two common protocols used with `INET` domain sockets are:
- **TCP**: Provides reliables, ordered, and error-checked delivery of data.
- **UDP**: Provides fast, connectionless data transmission without guarantees of delivery.

 
# Type of sockets
The BSD socket API supports several types of sockets, which determine how data is transmitted between processes:
- **Stream Sockets (SOCK_STREAM)**: These provide a reliable, connection-oriented communication protocol. Data is sent and received as a continuous stream of bytes. Typically used with `TCP`.
- **Datagram Sockets (SOCK_DGRAM)**: These provide a connectionless communication protocol. Data is sent in discrete packets, and delivery isn't guaranteed. Typically used with `UDP`.
- **Raw Sockets (SOCK_RAW)**: These allow processes to access lower-level network protocols directly, bypassing the standard `TCP` or `UDP` layers. Useful for custom protocol implementations or network monitoring tools.

# Addressing sockets
In the `INET` domain, sockets are identified by two components:
- **IP Address**: A 32-bit number (IPv4) or a 128-bit number (IPv6) that uniquely identifies a device on a network. IPv4 addresses are often represented in dotted decimal notation, such as `192.168.1.1`.
- **Port Number**: A 16-bit number that identifies a specific service or application on the device. For example, web servers typically use port 80 (HTTP) or 443 (HTTPS).

Check some of well-known services in Linux system via `/etc/services` file. Port under 1024 are often considered special and usually require special OS privileges to use.

```bash
┌──(dungcngo㉿kali)-[~/Network_Programming/foundational_knowledge]
└─$ cat /etc/services         
# Network services, Internet style
#
# Updated from https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml .
#
# New ports will be added on request if they have been officially assigned
# by IANA and used in the real-world or are needed by a debian package.
# If you need a huge list of used numbers please install the nmap package.

tcpmux		1/tcp				# TCP port service multiplexer
echo		7/tcp
echo		7/udp
discard		9/tcp		sink null
discard		9/udp		sink null
systat		11/tcp		users
daytime		13/tcp
daytime		13/udp
netstat		15/tcp
qotd		17/tcp		quote
chargen		19/tcp		ttytst source
chargen		19/udp		ttytst source
ftp-data	20/tcp
ftp		21/tcp
fsp		21/udp		fspd
ssh		22/tcp				# SSH Remote Login Protocol
telnet		23/tcp
smtp		25/tcp		mail
time		37/tcp		timserver
time		37/udp		timserver
whois		43/tcp		nicname
tacacs		49/tcp				# Login Host Protocol (TACACS)
tacacs		49/udp
domain		53/tcp				# Domain Name Server
domain		53/udp
bootps		67/udp
bootpc		68/udp
tftp		69/udp
gopher		70/tcp				# Internet Gopher
finger		79/tcp
http		80/tcp		www		# WorldWideWeb HTTP
kerberos	88/tcp		kerberos5 krb5 kerberos-sec	# Kerberos v5
...
```

# Socket APIs






























