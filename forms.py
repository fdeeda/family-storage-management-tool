from wtforms import StringField,SubmitField,SelectField,TextAreaField,PasswordField,BooleanField,FileField
from wtforms.validators import DataRequired,EqualTo,Length,Email,Optional
from flask_wtf.file import FileAllowed
from flask_wtf import FlaskForm

class SearchForm(FlaskForm):
    code_num=TextAreaField("请扫描条码或手动输入条码号",validators=[DataRequired()])
    submit=SubmitField("查询")

class CreateForm(FlaskForm):
    code_num=StringField("请扫描条码或手动输入条码号",validators=[])
    autogenerate=BooleanField("我不想自己输入条码号，让系统帮我随机生成")
    code_type=SelectField("请选择条码类型",choices=[("物品","物品"),("容器","容器")],validators=[DataRequired()])
    code_name=StringField("请输入名称",validators=[DataRequired()])
    code_place=SelectField("请输入存放地点（容器条码）",validators=[Optional()])
    img=FileField("上传照片（可选）",validators=[FileAllowed(["jpg","png","jpeg","bmp","webp"])])
    submit=SubmitField("添加")

class EditForm(FlaskForm):
    code_name=StringField("请输入名称",validators=[DataRequired()])
    code_place=StringField("请输入存放地点",validators=[DataRequired()])
    img=FileField("上传/修改照片（可选）",validators=[FileAllowed(["jpg","png","jpeg","bmp","webp"])])
    submit=SubmitField("修改")

class RegisterForm(FlaskForm):
    username=StringField("请输入用户名",validators=[DataRequired(),Length(1,20)])
    password=PasswordField("请输入密码",validators=[DataRequired(),Length(1,20)])
    password_confirm=PasswordField("请确认密码",validators=[DataRequired(),EqualTo("password",message="输入密码不一致！")])
    submit=SubmitField("注册")

class LoginForm(FlaskForm):
    username=StringField("请输入用户名/邮箱",validators=[DataRequired()])
    password=PasswordField("请输入密码",validators=[DataRequired()])
    rememberme=BooleanField("记住我")
    submit=SubmitField("登录")

class RedirectForm(FlaskForm):
    submit=SubmitField("前往绑定")

class EmailForm(FlaskForm):
    emailadd=StringField("请输入电子邮箱地址",validators=[DataRequired(),Email()])
    submit=SubmitField("绑定")

class TempForm(FlaskForm):
    content=TextAreaField("意见反馈在此处",validators=[DataRequired()])
    submit=SubmitField("提交")