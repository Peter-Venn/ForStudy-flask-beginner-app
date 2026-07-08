from sqlalchemy.engine import default

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, BooleanField, SubmitField
from wtforms.validators import DataRequired

class TaskForm(FlaskForm):
    # TODO：タイトルの入力欄を定義して下さい
    title = StringField('Title', validators=[DataRequired()])
    # TODO：詳細の入力欄を定義して下さい
    description = TextAreaField('Description', validators=[DataRequired()])
    # TODO：締切日の入力欄を定義して下さい
    deadline = DateField('Deadline', validators=[DataRequired()])
    # TODO：完了状態を表すチェックボックスを定義して下さい
    completed = BooleanField('Completed', default=False)
    # TODO：送信ボタンを定義して下さいS
    submit = SubmitField('Submit')