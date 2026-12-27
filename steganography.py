
from PIL import Image
import io


def encode_message(image_file, message):

    # Open image and convert to RGB
    image = Image.open(image_file).convert("RGB")

    pixels = list(image.getdata())

    # Convert message into binary
    binary_message = ''.join(format(ord(char), '08b') for char in message)

    # End marker
    binary_message += '1111111111111110'

    # Check image capacity
    if len(binary_message) > len(pixels) * 3:
        raise ValueError("Message is too large for this image!")

    new_pixels = []
    data_index = 0

    for pixel in pixels:

        new_pixel = list(pixel)

        for i in range(3):

            if data_index < len(binary_message):

                new_pixel[i] = (
                    (new_pixel[i] & 254) |
                    int(binary_message[data_index])
                )

                data_index += 1

        new_pixels.append(tuple(new_pixel))

    # Create encoded image in memory
    encoded_image = Image.new("RGB", image.size)
    encoded_image.putdata(new_pixels)

    output = io.BytesIO()
    encoded_image.save(output, format="PNG")
    output.seek(0)

    return output


def decode_message(image_file):

    image = Image.open(image_file).convert("RGB")

    pixels = list(image.getdata())

    binary_data = ""

    for pixel in pixels:
        for value in pixel:
            binary_data += str(value & 1)

    # Extract message using end marker
    end_marker = "1111111111111110"

    end_position = binary_data.find(end_marker)

    if end_position == -1:
        raise ValueError("No hidden message found!")

    binary_message = binary_data[:end_position]

    message = ""

    for i in range(0, len(binary_message), 8):

        byte = binary_message[i:i+8]

        if len(byte) == 8:
            message += chr(int(byte, 2))

    return message
