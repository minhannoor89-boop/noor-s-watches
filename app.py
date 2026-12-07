from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head><title>NOOR'S WATCHES</title>
    <style>
    body{font-family:Arial;text-align:center;background:#f5f5f5;padding:30px}
    h1{color:#111} .box{background:white;padding:20px;border-radius:15px;display:inline-block;margin:10px;width:250px}
    .btn{background:black;color:white;padding:12px 25px;border:none;border-radius:8px;font-size:16px}
    img{width:100%;border-radius:10px}
    </style></head>
    <body>
    <h1>NOOR'S WATCHES</h1>
    <p>Luxury Watches - Best Price in Pakistan | Cash on Delivery</p>
    <div class="box">
    <img src="https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500">
    <h3>Classic Black Watch</h3><p>Rs 2,999</p>
    <a href="https://wa.me/923000000000"><button class="btn">Order on WhatsApp</button></a>
    </div>
    <div class="box">
    <img src="https://images.unsplash.com/photo-1524592094714-0f0654e20314?w=500">
    <h3>Golden Luxury Watch</h3><p>Rs 4,999</p>
    <a href="https://wa.me/923000000000"><button class="btn">Order on WhatsApp</button></a>
    </div>
    <div class="box">
    <img src="https://images.unsplash.com/photo-1547996160-81dfa63595aa?w=500">
    <h3>Premium Silver Watch</h3><p>Rs 3,499</p>
    <a href="https://wa.me/923000000000"><button class="btn">Order on WhatsApp</button></a>
    </div>
    <br><br><p>WhatsApp: 0300-0000000 | Free Delivery All Pakistan</p>
    </body></html>
    """

if __name__ == '__main__':
    app.run()
