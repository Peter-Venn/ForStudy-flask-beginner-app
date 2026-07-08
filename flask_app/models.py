from xml.etree.ElementInclude import default_loader

from flask_sqlalchemy import SQLAlchemy
from typing_extensions import Any

db = SQLAlchemy()


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    # TODO：タイトルのカラムを定義して下さい
    title = db.Column(db.String, primary_key=False)
    # TODO：詳細のカラムを定義して下さい
    description = db.Column(db.Text, primary_key=False)
    # TODO：締切日のカラムを定義して下さい
    deadline = db.Column(db.Date, primary_key=False)
    # TODO：完了状態を表すカラムを定義して下さい
    completed = db.Column(db.Boolean, default=False ,primary_key=False)
