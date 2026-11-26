from cryptography.fernet import Fernet
import os

KEY_PATH = os.environ.get("FACE_KEY_PATH", "secret.key")
SOURCE_DIR = "images"
ENCRYPTED_DIR = "photos"


def load_key(path=KEY_PATH):
    with open(path, "rb") as key_file:
        return key_file.read()


def encrypt_images(path=SOURCE_DIR, encrypted_path=ENCRYPTED_DIR):
    cipher_suite = Fernet(load_key())
    if not os.path.exists(encrypted_path):
        os.makedirs(encrypted_path)

    for image_name in os.listdir(path):
        if image_name.endswith(".jpg") or image_name.endswith(".png"):
            image_path = os.path.join(path, image_name)
            with open(image_path, "rb") as image_file:
                image_data = image_file.read()

            encrypted_data = cipher_suite.encrypt(image_data)
            with open(os.path.join(encrypted_path, image_name + ".enc"), "wb") as encrypted_file:
                encrypted_file.write(encrypted_data)


if __name__ == "__main__":
    encrypt_images()
