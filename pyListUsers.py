import sys
from ldap3 import Server, Connection, ALL, NTLM, ALL_ATTRIBUTES, ALL_OPERATIONAL_ATTRIBUTES, AUTO_BIND_NO_TLS, SUBTREE
from ldap3.core.exceptions import LDAPCursorError
import wmi
from LGBWrapper import ad_wrapper


servername = '10.10.10.10'
domainname = 'LABO.local'
username = 'administrateur'
password = 'toleBREG73'

format_string = '{:25} {:>6} {:19} {:19} {}'
print(format_string.format('User', 'Logins', 'Last Login', 'Expires', 'Description'))

server = Server(servername, use_ssl=True, get_info=ALL)
conn = Connection(server, user="{}\\{}".format(domainname, username), password=password, auto_bind=True)


# LISTE DES UTILISATEURS

conn.search('ou=utilisateurs,dc={},dc=local'.format(domainname), '(objectclass=person)', attributes=[ALL_ATTRIBUTES, ALL_OPERATIONAL_ATTRIBUTES])
for e in conn.entries:
    try:
        desc = e.description
    except LDAPCursorError:
        desc = ""
    print(format_string.format(str(e.name), str(e.logonCount), str(e.lastLogon)[:19], str(e.accountExpires)[:19], desc))
    print(f"Prénom: {e.givenName}")
    print(f"Nom: {e.sn}")
    print(f"Nom Complet: {e.displayName}")
    print(f"Nom d'ouverture de session: {e.userPrincipalName}")
    print(f"Nom de session Windows 2000: {e.sAMAccountName}")
    try:
        profilePath = e.profilePath
    except:
        profilePath = "<pas de dossier de profil utilisateur>"
    print(f"Profil: {profilePath}")
    try:
        scriptPath = e.scriptPath
    except:
        scriptPath = "<pas de script de connexion>"
    print(f"Script: {scriptPath}")
    try:
        localPath = e.localPath
    except:
        localPath = "<pas de répertoire par défaut>"
    print(f"Chemin d'accès local: {localPath}")
    try:
        homeDrive = e.homeDrive
        homeDirectory = e.homeDirectory
        homeBase = "{} -> {}".format(homeDrive, homeDirectory)
    except:
        homeBase = "<pas de dossier de base>"
    print(f"Dossier de base: {homeBase}")



# CREATION D'UNE OU

oudn = "ou=test-ou,dc=labo,dc=local"
conn.add(oudn, 'organizationalUnit')
r = conn.result
if r['result'] != 0:
    print(f"NOK --> Something bad has happened: {r['description']}")
else:
    print("OK --> L'Unité d'Organisation a été créée.")

# SUPPRESSION D'UNE OU

oudn = "ou=test-ou,dc=labo,dc=local"
conn.delete(oudn)
r = conn.result
if r['result'] != 0:
    print(f"NOK --> Something bad has happened: {r['description']}")
else:
    print("OK --> L'Unité d'Organisation a été supprimée.")



# CREATION D'UN GROUPE D'UTILISATEURS



# AJOUT D'UN UTILISATEUR nommé Test avec mot de passe et activation du compte (par défaut désactivé)

# user_dn = "cn=Test,ou=utilisateurs,dc=lgb,dc=local"

# conn.add(dn=user_dn, attributes={'objectClass': ['user'], 'sn': 'test', 'givenName': 'utiltest', 'displayName': 'Utilisateur Test de Python', 'userPrincipalName': 'test@lgb.local', 'sAMAccountName': 'test'})
# print(conn.result)

# # Création d'un mot de passe pour l'utilisateur
# # La connexion avec l'AD DOIT ETRE en SSL sinon erreur
# conn.extend.microsoft.modify_password(user_dn, "A123456!!!")
# print(conn.result)

# # Activation du compte utilisateur
# # Les valeurs sont
# # ACCOUNTDISABLE - 2
# # NORMAL ACCOUNT - 512
# # Les autres valeurs existantes sont ici : https://docs.microsoft.com/en-US/troubleshoot/windows-server/identity/useraccountcontrol-manipulate-account-properties
# conn.modify(user_dn, {'userAccountControl': [('MODIFY_REPLACE', 512)]})
# r = conn.result
# print(r['result'])
# print(r['description'])



# INFORMATIONS SUR LE DOMAINE
ad = ad_wrapper.getActiveDirectoryDomain(servername=servername, username=username, password=password)
print(f"Domaine FQDN : {ad}")
dn = ad_wrapper.domaindnFromADFQDN(ad)
print(f"Domaine LDAP : {dn}")
