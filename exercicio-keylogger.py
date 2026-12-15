from pynput import keyboard

# Lista para armazenar a sequência de teclas da automação
sequencia_teclas = []


def ao_pressionar(tecla):
    try:
        print(f"Tecla pressionada: {tecla.char}")
        sequencia_teclas.append(tecla.char)
    except AttributeError:
        pass


def ao_soltar(tecla):
    if tecla == keyboard.Key.esc:
        print("\nGravação finalizada.")
        return False


print("exemplo didatico de keylogger (pressione 'esc' para encerrar)\n")

# Inicia o listener (escuta do teclado)
with keyboard.Listener(
    on_press=ao_pressionar, on_release=ao_soltar
) as listener:
    listener.join()

# Exibe o resultado capturado pronto para ser usado na automação
print("Sequência registrada:", sequencia_teclas)
