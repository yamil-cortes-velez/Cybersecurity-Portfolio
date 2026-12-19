from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# a device that can receive file links over telegram
class Device(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    wireguard_ip = db.Column(db.String(50))
    telegram_id = db.Column(db.String(50))

    def __repr__(self):
        return f"<Device {self.name}>"
