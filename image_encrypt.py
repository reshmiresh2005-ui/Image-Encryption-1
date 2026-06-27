from PIL import Image

KEY = 50

def encrypt_image(input_path, output_path):
    img = Image.open(input_path).convert("RGB")
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            pixels[x, y] = (
                (r + KEY) % 256,
                (g + KEY) % 256,
                (b + KEY) % 256
            )

    img.save(output_path)
    print("Encrypted image saved as:", output_path)


def decrypt_image(input_path, output_path):
    img = Image.open(input_path).convert("RGB")
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            pixels[x, y] = (
                (r - KEY) % 256,
                (g - KEY) % 256,
                (b - KEY) % 256
            )

    img.save(output_path)
    print("Decrypted image saved as:", output_path)


# Main Program
encrypt_image("car.png", "encrypted.png")
decrypt_image("encrypted.png", "decrypted.png")