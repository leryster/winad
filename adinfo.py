#!/usr/bin/env python3
"""
Audit des utilisateurs d'un domaine Active Directory.
Récupère :
  - Le nombre total d'utilisateurs
  - Les utilisateurs désactivés
  - La durée depuis la désactivation (basée sur le champ whenChanged)
"""

import getpass
import sys
from datetime import datetime, timezone

from ldap3 import ALL, NTLM, SUBTREE, Connection, Server

# ──────────────────────────────────────────────
#  CONFIGURATION
# ──────────────────────────────────────────────
DC_HOST = "ad01.labo.local"  # IP ou FQDN du contrôleur de domaine
DOMAIN = "labo.local"  # Nom du domaine
BASE_DN = "DC=labo,DC=local"  # Base DN (adapter aux composantes du domaine)

# ──────────────────────────────────────────────
#  CONSTANTES AD
# ──────────────────────────────────────────────
UAC_ACCOUNTDISABLE = 0x0002  # Bit 1 du champ userAccountControl


def build_base_dn(domain: str) -> str:
    """Construit automatiquement le Base DN à partir du nom de domaine."""
    return ",".join(f"DC={part}" for part in domain.split("."))


def connect_ldap(host: str, domain: str, username: str, password: str) -> Connection:
    """Établit une connexion LDAP authentifiée (NTLM)."""
    server = Connection(
        Server(host, get_info=ALL),
        user=f"{domain}\\{username}",
        password=password,
        authentication=NTLM,
        auto_bind=True,
        read_only=True,
    )
    return server


def get_all_users(conn: Connection, base_dn: str) -> list[dict]:
    """
    Recherche tous les comptes utilisateurs (personnes) du domaine.
    Exclut les comptes ordinateurs et les contacts.
    """
    search_filter = "(&(objectCategory=person)(objectClass=user))"
    attributes = [
        "sAMAccountName",
        "displayName",
        "mail",
        "userAccountControl",
        "whenCreated",
        "whenChanged",
        "lastLogonTimestamp",
    ]

    conn.search(
        search_base=base_dn,
        search_filter=search_filter,
        search_scope=SUBTREE,
        attributes=attributes,
    )

    users = []
    for entry in conn.entries:
        uac = (
            int(entry.userAccountControl.value) if entry.userAccountControl.value else 0
        )

        # --- Calcul « depuis combien de temps désactivé » ---
        disabled = bool(uac & UAC_ACCOUNTDISABLE)
        disabled_since = None
        disabled_duration = None

        if disabled and entry.whenChanged.value:
            # whenChanged est la meilleure approximation :
            # il est mis à jour quand on désactive le compte.
            when_changed = entry.whenChanged.value
            if when_changed.tzinfo is None:
                when_changed = when_changed.replace(tzinfo=timezone.utc)
            disabled_since = when_changed
            disabled_duration = datetime.now(timezone.utc) - when_changed

        users.append(
            {
                "sAMAccountName": str(entry.sAMAccountName),
                "displayName": str(entry.displayName)
                if entry.displayName.value
                else "",
                "mail": str(entry.mail) if entry.mail.value else "",
                "disabled": disabled,
                "whenCreated": entry.whenCreated.value,
                "whenChanged": entry.whenChanged.value,
                "disabled_since": disabled_since,
                "disabled_duration": disabled_duration,
            }
        )

    return users


def format_duration(td) -> str:
    """Formate un timedelta en chaîne lisible."""
    if td is None:
        return "N/A"
    total_seconds = int(td.total_seconds())
    days, remainder = divmod(total_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, _ = divmod(remainder, 60)
    parts = []
    if days > 0:
        parts.append(f"{days}j")
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}min")
    return " ".join(parts) if parts else "< 1 min"


def print_report(users: list[dict]) -> None:
    """Affiche le rapport d'audit."""
    total = len(users)
    disabled = [u for u in users if u["disabled"]]
    enabled = [u for u in users if not u["disabled"]]

    sep = "=" * 72

    print(f"\n{sep}")
    print("  RAPPORT D'AUDIT DES UTILISATEURS DU DOMAINE")
    print(f"{sep}\n")

    print(f"  👥  Nombre total d'utilisateurs   : {total}")
    print(f"  ✅  Comptes actifs                 : {len(enabled)}")
    print(f"  🚫  Comptes désactivés             : {len(disabled)}")
    print(
        f"  📊  Taux de comptes désactivés     : {len(disabled) / total * 100:.1f} %\n"
        if total
        else ""
    )

    if disabled:
        print(f"{sep}")
        print("  DÉTAIL DES COMPTES DÉSACTIVÉS")
        print(f"{sep}\n")

        # Tri par durée de désactivation décroissante
        disabled.sort(key=lambda u: u["disabled_duration"] or 0, reverse=True)

        header = (
            f"  {'Login':<25} {'Nom affiché':<30} {'Désactivé depuis':<22} {'Durée'}"
        )
        print(header)
        print("  " + "-" * (len(header) - 2))

        for u in disabled:
            since_str = (
                u["disabled_since"].strftime("%d/%m/%Y %H:%M")
                if u["disabled_since"]
                else "Inconnue"
            )
            print(
                f"  {u['sAMAccountName']:<25} "
                f"{u['displayName']:<30} "
                f"{since_str:<22} "
                f"{format_duration(u['disabled_duration'])}"
            )

        print()

    # ── Top 10 des comptes actifs sans connexion récente ──
    print(f"{sep}")
    print("  COMPTES ACTIFS — TRI PAR DERNIÈRE MODIFICATION (les plus anciens)")
    print(f"{sep}\n")

    enabled.sort(key=lambda u: u["whenChanged"] or datetime.min)
    for u in enabled[:10]:
        changed = (
            u["whenChanged"].strftime("%d/%m/%Y %H:%M") if u["whenChanged"] else "N/A"
        )
        print(
            f"  {u['sAMAccountName']:<25} {u['displayName']:<30} dernière modif : {changed}"
        )

    print(f"\n{sep}\n")


# ──────────────────────────────────────────────
#  MAIN
# ──────────────────────────────────────────────
def main():
    print("\n🔐  Connexion au contrôleur de domaine Active Directory\n")

    # Paramètres — modifiables en dur ou demandés interactivement
    host = input(f"  Serveur DC [{DC_HOST}] : ").strip() or DC_HOST
    domain = input(f"  Domaine    [{DOMAIN}]  : ").strip() or DOMAIN
    user = input("  Utilisateur           : ").strip()
    pwd = getpass.getpass("  Mot de passe          : ")

    base_dn = build_base_dn(domain)

    try:
        print("\n⏳  Connexion LDAP en cours…")
        conn = connect_ldap(host, domain, user, pwd)
        print(f"✅  Connecté à {host} en tant que {domain}\\{user}")
    except Exception as e:
        print(f"\n❌  Échec de connexion : {e}", file=sys.stderr)
        sys.exit(1)

    try:
        print("⏳  Récupération des utilisateurs…")
        users = get_all_users(conn, base_dn)
        print(f"✅  {len(users)} utilisateurs trouvés.")
    except Exception as e:
        print(f"\n❌  Erreur lors de la recherche LDAP : {e}", file=sys.stderr)
        sys.exit(1)
    finally:
        conn.unbind()

    print_report(users)


if __name__ == "__main__":
    main()
