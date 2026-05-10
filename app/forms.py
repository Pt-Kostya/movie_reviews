from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, FileAllowed
from wtforms import StringField, TextAreaField, SubmitField, SelectField, PasswordField, BooleanField, FileField
from wtforms.validators import Length, DataRequired, Email, EqualTo

from .models import Movie


class AddMovieForm(FlaskForm):
    title = StringField('Название', validators=[DataRequired(message='Поле не должно быть пустым'), Length(max=255, message='Название не может быть больше 50 символов')])
    description = TextAreaField('Описание', validators=[DataRequired(message='Поле не должно быть пустым')])
    image = FileField('Изображение', validators=[FileAllowed(['jpg', 'png', 'jpeg'], message = 'Поле не должно быть пустым')])
    submit = SubmitField('Добавить фильм')

class AddReviewForm(FlaskForm):
    name = StringField('Ваше имя', validators=[DataRequired(message='Поле не должно быть пустым'), Length(max=255, message='Название не может быть больше 50 символов')])
    text = TextAreaField('Текст отзыва', validators=[DataRequired(message='Поле не должно быть пустым')])
    score = SelectField('Оценка', choices=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    submit = SubmitField('Добавить отзыв')