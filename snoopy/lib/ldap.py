from impacket.ldap import ldap
import sys

def get_ldap_connection(domain_controller, username, password, distinguishedName, domain):
    last_error = None
    for scheme in ('ldaps', 'ldap'):
        try:
            ldap_connection = ldap.LDAPConnection(f'{scheme}://{domain_controller}', baseDN=distinguishedName)
            ldap_connection.login(username, password, domain)
            return ldap_connection
        except Exception as e:
            last_error = e
            if scheme == 'ldaps':
                print(f"[*] LDAPS connection failed ({e}), falling back to LDAP...")
    print(f"[!] Failed to connect to LDAP server: {last_error}")
    sys.exit(1)