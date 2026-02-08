import ldap3
import ldap3.extend.standard
import wmi


class LDAP():
    def __init__(self, ldap_server, ldap_user, ldap_password):
        self.server = ldap3.Server(ldap_server, get_info=ldap3.ALL)

        # conn = ldap3.Connection(server, user="lgb\\jdoe", password="A123456!", auto_bind=True)
        # On peut utiliser NTLM v2 pour se connecter à l'AD avec
        self.conn = ldap3.Connection(self.server, user=ldap_user, password=ldap_password, authentication=ldap3.NTLM)
        
        # self.conn = ldap3.Connection(self.server, auto_bind=True)
        self.conn.bind()

    def whoami(self):
        print(self.conn.extend.standard.who_am_i())

    def getAllUsers(self, uri):
        users = self.conn.search(uri, '(objectclass=person)', attributes=['sn','givenName','pwdLastSet','badPwdCount','lastLogon','lastLogoff','objectGUID','objectSID','whenCreated','whenChanged'])
        entry = self.conn.entries[0]
        print(entry)
        for e in self.conn.entries:
            print(f"sn={e.sn}, givenName={e.givenname} , pwdLastSet={e.pwdLastSet}, badPwdCount={e.badPwdCount}, objectGUID={e.objectGUID}, objectSID={e.objectSID}, whenCreated={e.whenCreated}, whenChanged={e.whenChanged}")
        return users

    def disconnect(self):
        self.conn.unbind()


def getFileShares(remote_machine, username, password):
    share_types = {
        0: "Disk Drive",
        1: "Print Queue",
        2: "Device",
        3: "IPC",
        2147483648: "Disk Drive Admin",
        2147483649: "Print Queue Admin",
        2147483650: "Device Admin",
        2147483651: "IPC Admin",
        -2147483648: "Disk Drive Admin",
        -2147483649: "Print Queue Admin",
        -2147483650: "Device Admin",
        -2147483651: "IPC Admin"
    }
    cwmi = wmi.WMI(computer=remote_machine, user=username, password=password)
    for share in cwmi.Win32_Share():
        print(f'{share.Name} -> {share.Path} [{share_types.get(share.Type)}]')


def guessRemoteDomainName(remote_machine, username, password):
    cwmi = wmi.WMI(remote_machine, user=username, password=password)
    cs = cwmi.Win32_ComputerSystem()
    return cs[0].Domain


if __name__ == '__main__':
    srv = "192.168.1.200"
    username ="labo\\administrateur"
    password = "toleBREG73"

    ldap = LDAP(srv, username, password)
    # print(ldap.conn)
    print(ldap.whoami())


    print(f'\nTrying to get all users for ADC {srv}...')
    u = ldap.getAllUsers('dc=labo,dc=local')

    ldap.disconnect()

    print(f'\nTrying to get file shares for {srv}...')
    getFileShares(srv, username, password)
    # print(guessRemoteDomainName(srv, username, password))

