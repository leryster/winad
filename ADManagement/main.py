import wmi
import PySimpleGUI as sg
import os
import socket
import ldap3
import ldap3.extend.standard

class NetworkAdapterInfo:
    def __init__(self):
        self.Caption = ""
        self.Description = ""
        self.SettingID = ""
        self.DHCPEnabled = False
        self.DefaultIPGateway = None
        self.DHCPServer = ""
        self.DNSDomain = ""
        self.DNSHostName = ""
        self.DNSServerSearchOrder = ""
        self.Index = -1
        self.InterfaceIndex = -1
        self.IPAddress = []
        self.IPEnabled = False
        self.IPSubnet = []
        self.MACAddress = ""
        self.ServiceName = ""

class NetworkAdapterConfiguration:
    nics = []
    def __init__(self, conn):
        for r in conn.Win32_NetworkAdapterConfiguration():
            nic = NetworkAdapterInfo()
            nic.Caption = r.Caption
            nic.Description = r.Description
            nic.SettingID = r.SettingID
            nic.DHCPEnabled = r.DHCPEnabled
            nic.DefaultIPGateway = r.DefaultIPGateway
            nic.DHCPServer = r.DHCPServer
            nic.DNSDomain = r.DNSDomain
            nic.DNSHostName = r.DNSHostName
            nic.DNSServerSearchOrder = r.DNSServerSearchOrder
            nic.Index = r.Index
            nic.InterfaceIndex = r.InterfaceIndex
            nic.IPAddress = r.IPAddress
            nic.IPEnabled = r.IPEnabled
            nic.IPSubnet = r.IPSubnet
            nic.MACAddress = r.MACAddress
            nic.ServiceName = r.ServiceName
            NetworkAdapterConfiguration.nics.append(nic)



class LDAP():
    def __init__(self, ldap_server, ldap_user, ldap_password):
        self.server = ldap3.Server(ldap_server, get_info=ldap3.ALL)
        # conn = ldap3.Connection(server, user="lgb\\jdoe", password="A123456!", auto_bind=True)
        # On peut utiliser NTLM v2 pour se connecter à l'AD avec
        self.conn = ldap3.Connection(ldap_server, user=ldap_user, password=ldap_password, authentication=ldap3.NTLM)
        # self.conn = ldap3.Connection(self.server, auto_bind=True)
        self.conn.bind()

    def who(self):
        print(self.conn.extend.standard.who_am_i())

    def getAllUsers(self, uri):
        users = self.conn.search(uri, '(objectclass=person)', attributes=['sn','givenName','objectGUID','objectSID'])
        entry = self.conn.entries[0]
        print(entry)
        for e in self.conn.entries:
            print(f"{e.givenname} , {e.objectGUID}, {e.objectSID}")
        return users

    def disconnect(self):
        self.conn.unbind()

def getFileShares(remote_machine, username, password):
    cwmi = wmi.WMI(computer=remote_machine, user=username, password=password)
    for share in cwmi.Win32_Share():
        print(share.Name, share.Path)


def guessRemoteDomainName(remote_machine, username, password):
    cwmi = wmi.WMI(remote_machine, user=username, password=password)
    cs = cwmi.Win32_ComputerSystem()
    return cs[0].Domain




sg.theme('LightGrey1')
layout = [
    [sg.Text('Contrôleur', size=12), sg.Input(key='-dc-', size=30)],
    [sg.Text('Domaine', size=12), sg.Input(key='-domain-', size=30)],
    [sg.Text('Utilisateur', size=12), sg.Input(key='-username-', size=30)],
    [sg.Text('Mot de passe', size=12), sg.Input(key='-password-', size=30)],
    # [sg.Push(), sg.Button('AutoFill', key='-autofill-'), sg.Button('Connexion', key='-connection-'), sg.Push()]
    [sg.Push(), sg.Button('Connexion', key='-connection-'), sg.Push()]
]


def guessRemoteDomainName(remote_computer, username, password):
    try:
        cwmi = wmi.WMI(remote_computer, username, password)
        cs = cwmi.Win32_ComputerSystem()
        return cs[0].Domain
    except:
        return None

def get_logon_server():
    conn = wmi.WMI()
    for n in conn.Win32_NetworkLoginProfile():
        logonserver = n.LogonServer
    return logonserver


def get_network_addresses():
    conn = wmi.WMI()
    return NetworkAdapterConfiguration(conn)


def whoami():
    user = None
    domain = None
    conn = wmi.WMI()
    for u in conn.Win32_ComputerSystem():
        user = u.username
        domain = u.domain

    return (user,domain)


def autofill(window, domain, user):
    window['-domain-'].update(domain)
    window['-username-'].update(user)
    # window.fill({'-domain-':domain, '-username-':user, '-password-':'toto'})
    # TODO : Récupérer le nom ou l'ip du contrôleur de domaine inscrit dans la machine actuelle
    window.refresh()


def main2():
    logon_server = get_logon_server()
    if logon_server == "\\\\*":
        logon_server = os.environ['LOGONSERVER']
    if len(logon_server) > 2:
        logon_server = logon_server[2:]
    logon_server_ip = socket.gethostbyname(logon_server)
    print(f'DC={logon_server} at {logon_server_ip}')

    get_network_addresses()
    nicaddr = ''
    for nic in NetworkAdapterConfiguration.nics:
        if nic.IPEnabled:
            # On ne veut prendre que la première carte réseau détectée
            # TODO : s'assurer que c'est la bonne carte valide
            if nic.IPAddress is not None:
                print(f'{nic.IPAddress[0]} : {nic.Description}')
                nicaddr = nic.IPAddress[0]
                break

    user, domain = whoami()
    print(f'Username: {user}')
    print(f'Domain: {domain}')
    window = sg.Window("Gestion d'utilisateurs AD", layout)
    while True:
        event, values = window.read()
        print(event, values)

        if event == sg.WIN_CLOSED:
            break

        if event == '-connection-':
            print("Tentative de connexion")
            d = guessRemoteDomain()

        if event == '-autofill-':
            autofill(window, domain, user)

    window.close()



def main():
    srv = "10.10.10.10"
    username ="labo\\administrateur"
    password = "toleBREG73"

    print("-----FILE SHARES-----")
    getFileShares(srv, username, password)
    print("-----REMOTE DOMAIN NAME-----")
    remote_domain = guessRemoteDomainName(srv, username, password)
    print(remote_domain)

    window = sg.Window("Gestion des utilisateurs AD", layout)
    while True:
        event, values = window.read()
        if event == sg.WIN_CLOSED:
            break
    
    window.close()


if __name__ == '__main__':
    main()
