import ldap3
from ldap3.extend.microsoft.modifyPassword import *
from ldap3.extend.microsoft.unlockAccount import *


def createOU(conn, ou_path):
    object_class = "organizationalUnit"
    conn.add(ou_path, object_class)
    print(f"Adding OU : {conn.result}")
    if conn.result["result"] == 0:
        print("OU Object created successfully.")
    else:
        print(f"Error : {conn.result['description']}")


def createGroup(conn, ou=None, group_name=None):
    object_class = "group"
    attrs = {"cn": group_name, "description": group_name, "sAMAccountName": group_name}
    dn_group = f"cn={group_name}"
    if ou is not None:
        dn_group += f",ou={ou}"
    dn_group += ",dc=labo,dc=local"
    conn.add(dn_group, object_class, attrs)
    print(conn.result)


def createUser(conn):
    attrs = {
        "givenName": "Alain",
        "sAMAccountName": "afini",
        "sn": "FINI",
        "userPrincipalName": "afini@labo.local",
        "displayName": "Alain FINI",
        "name": "Alain FINI",
    }

    # GOOD
    # conn.add('cn=Alain FINI,ou=testou,dc=labo,dc=local', ['person', 'user'], attrs)
    # print(conn.result)
    ad_unlock_account(conn, "cn=Alain FINI,ou=testou,dc=labo,dc=local")
    print(conn.result)

    dn = "cn=Alain FINI,ou=testou,dc=labo,dc=local"
    # ad_modify_password(conn, 'cn=Alain FINI,ou=testou,dc=labo,dc=local', new_password='A123456!', old_password=None)
    ldap3.extend.microsoft.modifyPassword.ad_modify_password(
        conn, dn, "A123456!", None, controls=None
    )
    print(conn.result)

    # GOOD
    changeUACAttribute = {
        "userAccountControl": (MODIFY_REPLACE, [512])
    }  # Add 0x200 as an account type = ACCOUNT_NORMAL
    conn.modify("cn=Alain FINI,ou=testou,dc=labo,dc=local", changes=changeUACAttribute)
    print(conn.result)


# Connection to the LDAP Server
ad_server = "192.168.1.14"
# server = ldap3.Server('10.10.10.10', port=389)
server = ldap3.Server(ad_server, get_info=ldap3.ALL, use_ssl=True)
conn = ldap3.Connection(
    server,
    "LABO\\administrateur",
    "toleBREG73",
    authentication=ldap3.NTLM,
    auto_bind=True,
)
print(conn)
# conn.search('dc=labo,dc=local', '(objectclass=user)', attributes=['memberOf'])
# print(conn.entries)

conn.search("dc=labo,dc=local", "(objectclass=user)", attributes=ldap3.ALL_ATTRIBUTES)
print(conn.entries)

# # Create an OU
# createOU(conn, 'OU=testOU,dc=labo,dc=local')

# # Create groups
# for i in range(3):
#     grpname = f'Groupe G{i}'
#     createGroup(conn, ou='testOU', group_name=grpname)


# # Create a user
# createUser(conn)

# # Add user to group
# ldap3.extend.microsoft.addMembersToGroups.ad_add_members_to_groups(conn, 'cn=Alain FINI,ou=testou,dc=labo,dc=local', 'cn=Groupe G0,OU=testou,dc=labo,dc=local')
# print(conn.result)
