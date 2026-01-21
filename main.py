"""
Blackout Screen – Projeto Portfólio

Cobre a tela inteira com uma janela preta por alguns segundos
e depois fecha automaticamente.
"""

import argparse
import sys
import tkinter as tk



def parse_args():
    parser = argparse.ArgumentParser(description="Blackout fullscreen por alguns segundos.")
    parser.add_argument("--seconds", type=float, default=5.0)
    parser.add_argument("--message", type=str, default="Tela voltou ao normal.")
    return parser.parse_args()



def main():
    args = parse_args()

    if args.seconds <= 0:
        print("Erro: --seconds deve ser maior que zero.", file=sys.stderr)
        return 1

    root = tk.Tk()

    # Remove bordas
    root.overrideredirect(True)

    # Sempre no topo
    root.attributes("-topmost", True)

    # Descobre tamanho da tela
    largura = root.winfo_screenwidth()
    altura = root.winfo_screenheight()

    # Define tamanho da janela = tela inteira
    root.geometry(f"{largura}x{altura}+0+0")

    # Cor preta
    root.configure(bg="black", cursor="none")

    # Fecha depois de X segundos
    root.after(int(args.seconds * 1000), root.destroy)

    root.mainloop()

    print(args.message)
    return 0



if __name__ == "__main__":
    raise SystemExit(main())

