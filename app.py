
from flask import Flask, render_template, request, send_file, flash, redirect, url_for
import os

from steganography import encode_message, decode_message
from encryption import encrypt_message, decrypt_message

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY", "secretpixel_local_key")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Encode page
@app.route("/encode", methods=["GET", "POST"])
def encode():

    if request.method == "POST":

        if "image" not in request.files:
            flash("Please upload an image!")
            return redirect(url_for("encode"))

        image = request.files["image"]
        message = request.form.get("message", "")
        password = request.form.get("password", "")

        if image.filename == "" or not message.strip() or not password:
            flash("Please provide image, message and password!")
            return redirect(url_for("encode"))

        try:
            encrypted_message = encrypt_message(message, password)

            encoded_image = encode_message(
                image,
                encrypted_message
            )

            return send_file(
                encoded_image,
                mimetype="image/png",
                as_attachment=True,
                download_name="secret_image.png"
            )

        except Exception as e:
            flash(str(e))
            return redirect(url_for("encode"))

    return render_template("encode.html")


# Decode page
@app.route("/decode", methods=["GET", "POST"])
def decode():

    if request.method == "POST":

        if "image" not in request.files:
            flash("Please upload an encoded image!")
            return redirect(url_for("decode"))

        image = request.files["image"]
        password = request.form.get("password", "")

        if image.filename == "" or not password:
            flash("Please upload image and enter password!")
            return redirect(url_for("decode"))

        try:
            encrypted_message = decode_message(image)

            secret_message = decrypt_message(
                encrypted_message,
                password
            )

            return render_template(
                "decode.html",
                secret_message=secret_message
            )

        except Exception as e:
            flash(str(e))
            return redirect(url_for("decode"))

    return render_template("decode.html")


if __name__ == "__main__":
    app.run(debug=True)
