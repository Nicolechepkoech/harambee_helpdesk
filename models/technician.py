from models import db


class Technician(db.Model):

    __tablename__ = "technicians"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    contact = db.Column(
        db.String(100),
        nullable=False
    )

    def __repr__(self):
        return f"<Technician {self.name}>"