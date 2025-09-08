#Das Programm erzeugt und erweitert eine Datei mit dem Namen "connection.log" an der Stelle von der der Code ausgeführt wird.

import socket
import os
import datetime
import time

FILE = os.path.join(os.getcwd(), "connection.log")

def connection_check(host="8.8.8.8", port=53, timeout=3):
    """
    Host: 8.8.8.8 (google-public-dns-a.google.com)
    OpenPort: 53/tcp
    Service: domain (DNS/TCP)
    """
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error as ex:
        return False
    

#IP Adresse des Routers von Außen: 217.230.59.96
def check_router_out(host="217.230.59.96", port=80, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error as ex:
        return False

#IP Adresse des Routers von Innen: 192.168.178.1
def check_router_in(host="192.168.178.1", port=80, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error as ex:
        return False

#IP Adresse des WLAN Access Points im Anbau; 192.168.178.101
def check_wlanap(host="192.168.178.101", port=53, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error as ex:
        return False
    
def downtime(start, stop):
    time_difference = stop - start
    seconds = float(str(time_difference.total_seconds()))
    return str(datetime.timedelta(seconds=seconds)).split(".")[0]

def initial_check():
    if connection_check():
        connected = "\nCONNECTION AVAILABLE\n"
        print(connected)
        connection_available_time = datetime.datetime.now()
        acquiring_message = "Connection available at: " + str(connection_available_time).split(".")[0]
        print(acquiring_message)

        with open(FILE, "a") as file:
            file.write(connected)
            file.write(acquiring_message)

        return True
    
    else:
        not_connected = "\nCONNECTION NOT AVAILABLE\n"
        print(not_connected)

        with open(FILE, "a") as file:
            file.write(not_connected)

        return False
    
def main():
    monitor_start_time = datetime.datetime.now()
    monitoring_date_time = "Monitoring started at: " + str(monitor_start_time).split(".")[0]

    if initial_check():
        print(monitoring_date_time)

    else:
        while True:
            if not connection_check():
                time.sleep(1)

            else:
                initial_check()
                print(monitoring_date_time)
                break
    
    with open(FILE, "a") as file:
        file.write("\n")
        file.write(monitoring_date_time + "\n")

    while True:
        if connection_check():
            time.sleep(5)

        else:
            down_time = datetime.datetime.now()
            fail_message = "Connection to Google DNS failed at : " + str(down_time).split(".")[0]
            print(fail_message)

            fail_message_out = "Connection to router from outside failed"
            fail_message_in = "Connection to router from inside failed"
            fail_message_wlanap = "Connection to Wlan AP in Anbau failed"
            if not check_router_out():
                print(fail_message_out)
                fail_message = fail_message + "\n" + fail_message_out
            if not check_router_in():
                print(fail_message_in)
                fail_message = fail_message + "\n" + fail_message_in
            if not check_wlanap():
                print(fail_message_wlanap)
                fail_message = fail_message + "\n" + fail_message_wlanap

            with open(FILE, "a") as file:
                file.write(fail_message+ "\n" )

            while not connection_check():
                time.sleep(1)

            up_time = datetime.datetime.now()

            uptime_message = "Connection available again at: " + str(up_time).split(".")[0]
            down_time = downtime(down_time, up_time)
            time_not_connected = "Connection was unavailable for: " + down_time

            print(uptime_message)
            print(time_not_connected)

            with open(FILE, "a") as file:
                file.write(uptime_message + "\n")
                file.write(time_not_connected + "\n")

main()