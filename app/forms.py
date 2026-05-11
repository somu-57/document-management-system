from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FileField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Optional
from flask_wtf.file import FileRequired, FileAllowed

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired()])
    password = StringField('Password', validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = StringField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class DocumentForm(FlaskForm):
    title = StringField('Document Title', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[Optional()])
    file = FileField('File', validators=[FileRequired(), FileAllowed(['pdf', 'doc', 'docx', 'txt', 'png', 'jpg', 'xls', 'xlsx'])])
    category = SelectField('Category', choices=[('general', 'General'), ('legal', 'Legal'), ('finance', 'Finance'), ('hr', 'HR'), ('other', 'Other')])
    tags = StringField('Tags (comma separated)', validators=[Optional()])
    submit = SubmitField('Upload Document')