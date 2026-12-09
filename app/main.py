
from ollama_client import ask_model


def main():
    print("=== LOCAL AI AGENT ===")
    print("Modelo local conectado.")
    print("Escribe 'salir' para terminar.\n")

    while True:
        user_input = input("Tú: ")

        if user_input.lower() == "salir":
            print("Agente finalizado.")
            break

        try:
            print("\nAgente: ", end="", flush=True)
            ask_model(user_input)
            print()

        except Exception as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
