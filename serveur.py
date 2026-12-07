
import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 6000
MENU = "1 : écrire un message   2 : voir la conversation >"

conversation = []
lock = threading.Lock()


def ajouter_ligne(ligne):
    with lock:
        conversation.append(ligne)
    print(ligne)


def lire_ligne(fichier):
    ligne = fichier.readline()
    if not ligne:
        return None
    return ligne.rstrip("\r\n")


def envoyer_ligne(conn, texte):
    conn.sendall((texte + "\n").encode("utf-8"))


def gerer_client(conn, addr):
    pseudo = None
    try:
        fichier = conn.makefile("r", encoding="utf-8", newline="\n")

        # 1. Demande et validation du pseudo (non vide)
        envoyer_ligne(conn, "Choisissez un pseudo >")
        while True:
            reponse = lire_ligne(fichier)
            if reponse is None:
                return
            pseudo_test = reponse.strip()
            if pseudo_test:
                pseudo = pseudo_test
                break
            envoyer_ligne(conn, "Pseudo invalide.")
            envoyer_ligne(conn, "Choisissez un pseudo >")

        # 2. Arrivée annoncée + bienvenue + premier menu
        ajouter_ligne(f"*** {pseudo} s'est connecté(e)")
        envoyer_ligne(conn, f"Bienvenue {pseudo} !")
        envoyer_ligne(conn, MENU)

        # 3. Boucle principale du menu
        while True:
            choix = lire_ligne(fichier)
            if choix is None:
                return
            choix = choix.strip()

            if choix == "1":
                envoyer_ligne(conn, "Votre message >")
                msg = lire_ligne(fichier)
                if msg is None:
                    return
                # Retire les '>' et espaces finaux pour ne pas imiter une invite
                msg_nettoye = msg.rstrip("> ").rstrip()
                if not msg_nettoye:
                    envoyer_ligne(conn, "Message vide.")
                else:
                    horodatage = datetime.now().strftime("%H:%M")
                    ajouter_ligne(f"[{horodatage}] {pseudo} : {msg_nettoye}")
                    envoyer_ligne(conn, "Message envoyé.")
                envoyer_ligne(conn, MENU)

            elif choix == "2":
                envoyer_ligne(conn, "--- conversation ---")
                with lock:
                    copie = list(conversation)
                for ligne in copie:
                    envoyer_ligne(conn, ligne)
                envoyer_ligne(conn, "--- fin ---")
                envoyer_ligne(conn, MENU)

            else:
                envoyer_ligne(conn, "Choix invalide.")
                envoyer_ligne(conn, MENU)

    except (ConnectionResetError, OSError):
        pass
    finally:
        if pseudo is not None:
            ajouter_ligne(f"*** {pseudo} s'est déconnecté(e)")
        try:
            conn.close()
        except OSError:
            pass


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as serveur:
        serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        serveur.bind((HOST, PORT))
        serveur.listen()
        print(f"Serveur en écoute sur {HOST}:{PORT}")

        while True:
            conn, addr = serveur.accept()
            t = threading.Thread(target=gerer_client, args=(conn, addr), daemon=True)
            t.start()


if __name__ == "__main__":
    main()