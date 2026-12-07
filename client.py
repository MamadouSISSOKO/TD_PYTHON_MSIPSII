import socket

HOST = "127.0.0.1"
PORT = 6000


def main():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.connect((HOST, PORT))
            fichier = sock.makefile("r", encoding="utf-8", newline="\n")

            while True:
                # Lit et affiche toutes les lignes jusqu'à une invite finissant par '>'
                while True:
                    ligne = fichier.readline()
                    if not ligne:
                        print("\nDéconnecté du serveur.")
                        return
                    ligne = ligne.rstrip("\r\n")
                    if ligne.endswith(">"):
                        saisie = input(ligne + " ")
                        sock.sendall((saisie + "\n").encode("utf-8"))
                        break
                    print(ligne)

    except ConnectionRefusedError:
        print(f"Connexion refusée : le serveur {HOST}:{PORT} n'est pas lancé.")
    except (KeyboardInterrupt, EOFError):
        print("\nFermeture du client.")


if __name__ == "__main__":
    main()