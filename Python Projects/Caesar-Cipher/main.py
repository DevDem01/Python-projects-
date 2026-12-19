import caesar_art
import caesar_cipher



def main():
    while True:
        print(caesar_art.logo)
        print("Enter stop for first prompt to end chat.")
        user_text = input("Enter text please: ").strip()
        if user_text.lower() == "stop":
            break

        user_shift = int(input("Enter shift amount: "))
        user_direction = input(
            "Please enter desired direction (encode/decode): "
        ).strip()
        print(caesar_cipher.caesar(user_text, user_shift, user_direction))


if __name__ == "__main__":
    main()
