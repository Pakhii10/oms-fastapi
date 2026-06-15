import qrcode
import os


def generate_qr(order_id, amount):

    payment_text = (
        f"Order ID: {order_id}\n"
        f"Amount: ₹{amount}"
    )

    filename = f"qr_{order_id}.png"

    path = os.path.join(
        "uploads",
        filename
    )

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    qr = qrcode.make(payment_text)

    qr.save(path)

    return path