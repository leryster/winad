import ldap3
import wmi

ldap_server = "192.168.1.14"
server = ldap3.Server(ldap_server, get_info=ldap3.ALL)
# conn = ldap3.Connection(server, user="labo\\administrateur", password="toleBREG73", auto_bind=True)
conn = ldap3.Connection(server, auto_bind=True)
# conn.bind()

print(server.info)
print(conn)

print(conn.extend.standard.who_am_i())

conn.unbind()


c = wmi.WMI(computer=ldap_server, user="labo\\administrateur", password="toleBREG73")
for share in c.Win32_Share():
    print(share.Name, share.Path)
