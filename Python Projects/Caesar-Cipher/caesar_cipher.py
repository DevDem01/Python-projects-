import string
import caesar_art

lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase


def caesar(text, shift, direction):
    transformed_text = ""

    if direction.lower().strip() == "decode":
        shift = -shift

    for letter in text:
        if letter in lowercase:
            alpha_index = lowercase.index(letter)
            new_index = (alpha_index + shift) % 26
            transformed_text += lowercase[new_index]
        elif letter in uppercase:
            alpha_index = uppercase.index(letter)
            new_index = (alpha_index + shift) % 26
            transformed_text += uppercase[new_index]
        else:
            transformed_text += letter

    return transformed_text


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
        print(caesar(user_text, user_shift, user_direction))


if __name__ == "__main__":
    main()


