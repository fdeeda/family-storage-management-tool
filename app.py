import code_generate
import random
from flask import Flask,url_for,redirect,flash,request,send_from_directory,send_file
from flask import render_template
from flask_sqlalchemy import SQLAlchemy
from flask_bootstrap import Bootstrap5
from flask_login import current_user,login_user,logout_user,LoginManager,UserMixin,login_required
from forms import *
from database import *
import time
import os
from itsdangerous import TimedSerializer as Serializer
from flask_mail import Mail,Message
from functools import cmp_to_key
import sys
import threading
import pygal
import uuid
import barcode
from barcode.writer import ImageWriter
#import platform
import shutil
import json
import pyttsx3
from fuzzywuzzy import process,fuzz
from werkzeug.security import generate_password_hash,check_password_hash

app=Flask(__name__)
bootstrap=Bootstrap5(app)
basedir=os.path.abspath(os.getcwd())
if not os.path.exists(os.path.join(basedir,"_internal","static")):
    os.makedirs(os.path.join(basedir,"_internal","static"))
    os.mkdir(os.path.join(basedir,"static"))
if not os.path.exists(os.path.join(basedir,"temp")):
    os.mkdir(os.path.join(basedir,"temp"))
app.config["SQLALCHEMY_DATABASE_URI"]=\
"sqlite:///"+os.path.join(basedir,"data.sqlite")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
app.config["SECRET_KEY"]="nosecretkey"
db.init_app(app)
if not os.path.exists(os.path.join(basedir,"generated.txt")):
    file=open("generated.txt","w")
    file.write("")
    file.close()
login_manager.init_app(app)
login_manager.login_view="loginpage"
app.config.update(  
    MAIL_SERVER='smtp.163.com',  
    MAIL_PORT=587,  
    MAIL_USE_SSL=True,  
    MAIL_USERNAME='notehelper2023@163.com',  
    MAIL_PASSWORD='JNKDTESOWFHPKTCA'
)
mail=Mail(app)
@login_manager.user_loader
def load_user(userid):
    return User.query.get(int(userid))

class Config:
    BOOTSTRAP_BOOTSWATCH_THEME = "lumen"
app.config.from_object(Config)

class CustomWriter(ImageWriter):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        font_path=""
        font_path=os.path.join(basedir,"msyh.ttc")
        self.font_path=font_path


"""
这段暂留，AI发力了
_render_template=original_render_template
def render_template(template, **context):
    theme=open("theme.txt","r").read()
    auto_context={
        "theme":theme
    }
    final={**auto_context,**context}
    return _render_template(template, **final)

# 将自定义函数绑定到app和全局
app.render_template = render_template
globals()['render_template'] = render_template
"""

caption="请扫描条码"
code_num=""
code_type=""
code_place=""
code_name=""
time_stamp=""
relist={}
isreading=False
if not os.path.exists(os.path.join(basedir,"data.sqlite")):
    with app.app_context():
        db.create_all()

@app.route("/query",methods=["POST","GET"])
def root():
    global caption
    global code_num
    global code_name
    global code_type
    global code_place
    global time_stamp
    global relist
    form=SearchForm()
    ii=Book.query.all()
    iii=[]
    relist1=[]
    
    def compare(x,y):
        if x.searchtimes < y.searchtimes:
            return 1
        elif x.searchtimes > y.searchtimes:
            return -1
        else:
            return 0
    
    ii.sort(key=cmp_to_key(compare))
    for i in range(3):
        try:
            iii.append(ii[i])
        except:
            break
    
    for i in iii:
        if i.type=="物品":
            container_search=Book.query.filter_by(id=i.place).first()
            # 修复：检查 container_search 是否为 None
            place_name = container_search.name if container_search else "未知容器"
            ret={}
            ret["id"]=i.id
            ret["name"]=i.name
            ret["type"]=i.type
            ret["place"]=place_name
            ret["timestamp"]=i.timestamp
            ret["belong"]=i.belong
            ret["imgdire"]=i.imgdire
            relist1.append(ret)
        else:
            ret={}
            ret["id"]=i.id
            ret["name"]=i.name
            ret["type"]=i.type
            ret["place"]=""
            ret["timestamp"]=i.timestamp
            ret["belong"]=i.belong
            ret["imgdire"]=i.imgdire
            relist1.append(ret)
    
    if form.validate_on_submit():
        code_num=form.code_num.data
        caption="请扫描条码"
        code_num=""
        code_type=""
        code_place=""
        code_name=""
        time_stamp=""
        ll=form.code_num.data.split()
        ll=[i for i in ll if i!=""]
        
        for i in ll:
            book1=Book.query.all()
            book=[]
            book_name=[]
            for j in book1:
                book.append(j.id)
                book_name.append(j.name)
            
            result_id=process.extractOne(form.code_num.data,book,scorer=fuzz.WRatio)
            result_name=process.extractOne(form.code_num.data,book_name,scorer=fuzz.WRatio)
            
            if result_id[1]>result_name[1]:
                book=Book.query.filter_by(id=result_id[0]).first()
                book_name=None
            else:
                book_name=Book.query.filter_by(name=result_name[0]).all()
                book=None
            
            if book is None:
                if len(book_name)==0:
                    relist["无搜索结果"]=("","","","")
                else:
                    for j in book_name:
                        # 修复：检查 j.place 是否存在，以及 container_search 是否为 None
                        if j.type == "物品" and j.place:
                            container_search=Book.query.filter_by(id=j.place).first()
                            place_name = container_search.name if container_search else "未知容器"
                        else:
                            place_name = ""
                        
                        j.searchtimes+=1
                        db.session.add(j)
                        db.session.commit()
                        relist[j.id]=(j.type,j.name,place_name,j.timestamp,j.belong,j.imgdire)
            elif book is not None:
                if book.type=="物品" and book.place:
                    container=Book.query.filter_by(id=book.place).first()
                    code_place=container.name if container else "未知容器"
                else:
                    code_place=""
                
                code_num=form.code_num.data
                form.code_num.data=""
                caption="搜索词条"+code_num+"的搜索结果"
                code_type=book.type
                code_name=book.name
                time_stamp=book.timestamp
                belong=book.belong
                imgdire=book.imgdire
                book.searchtimes+=1
                db.session.add(book)
                db.session.commit()
                relist[book.id]=(code_type,code_name,code_place,time_stamp,belong,imgdire)
        
        return redirect(url_for("root"))
    
    return render_template("index.html",\
                           caption=caption,
                           form=form,
                           relist=relist,
                           relist1=relist1)

def readsomething(readstring):
    engine=pyttsx3.init()
    engine.say(readstring)
    engine.runAndWait()

@app.route("/speakitem/<code_number>")
def speakitem(code_number):
    book=Book.query.filter_by(id=code_number).first()
    if book is None:
        pass
    else:
        if book.type=="容器":
            count=0
            items=Book.query.filter_by(place=book.id).all()
            itemstring=""
            for i in items:
                itemstring+=i.name+"、"
                count+=1
            readstring="现在正在朗读容器"+book.name+"，它属于"+book.belong+"，容器里的物品有："+itemstring+"总共"+str(count)+"件物品。"
            if not isreading:
                thread=threading.Thread(target=lambda:readsomething(readstring))
                thread.start()
        else:
            container=Book.query.filter_by(id=book.place).first()
            readstring="现在朗读物品"+book.name+"，它属于"+book.belong+"，存放在"+container.name+"容器当中。"
            if not isreading:
                thread=threading.Thread(target=lambda:readsomething(readstring))
                thread.start()
    return redirect(url_for("root"))

@app.route("/addcode",methods=["POST","GET"])
@login_required
def addcodepage():
    containers=Book.query.filter_by(type="容器").all()
    choicelist=[]
    for c in containers:
        choicelist.append((c.id,c.name+"-"+c.id))
    class CurrentCreateForm(CreateForm):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.code_place.choices=choicelist
    form=CurrentCreateForm()
    if form.validate_on_submit():
        if form.autogenerate.data:
            form.code_num.data=str(uuid.uuid4())
        elif not form.autogenerate.data and form.code_num.data=="":
            flash("请输入条码号/编号！")
            return redirect(url_for("addcodepage"))
        existing_book = Book.query.filter_by(id=form.code_num.data).first()
        if existing_book is None:
            if form.code_type.data=="物品":
                existing_container=Book.query.filter_by(id=form.code_place.data).first()
                if existing_container is None or existing_container.type!="容器":
                    flash("指定容器不存在！")
                    return redirect(url_for("root"))
                else:
                    try:
                        extraname=str(time.time())
                        nowtime=time.strftime("%Y-%m-%d %H:%M:%S")
                        if form.img.data.filename!="":
                            savepath=os.path.join(basedir,"static")
                            savepath1=os.path.join(basedir,"_internal","static")
                            form.img.data.save(os.path.join(savepath,extraname+form.img.data.filename))
                            shutil.copy2(os.path.join(savepath,extraname+form.img.data.filename),os.path.join(savepath1,extraname+form.img.data.filename))
                            newbook=Book(id=form.code_num.data,name=form.code_name.data,type=form.code_type.data,place=form.code_place.data,timestamp=nowtime,belong=current_user.username,imgdire=extraname+form.img.data.filename)
                            db.session.add(newbook)
                            db.session.commit()
                        else:
                            newbook=Book(id=form.code_num.data,name=form.code_name.data,type=form.code_type.data,place=form.code_place.data,timestamp=nowtime,belong=current_user.username,imgdire="")
                            db.session.add(newbook)
                            db.session.commit()
                    except Exception as e:
                        print(e)
            elif form.code_type.data=="容器":
                existing_container=Book.query.filter_by(id=form.code_num.data).first()
                if existing_container is None:
                    extraname=str(time.time())
                    nowtime=time.strftime("%Y-%m-%d %H:%M:%S")
                    if form.img.data.filename!="":
                        savepath=os.path.join(basedir,"static")
                        savepath1=os.path.join(basedir,"_internal","static")
                        form.img.data.save(os.path.join(savepath,extraname+form.img.data.filename))
                        shutil.copy2(os.path.join(savepath,extraname+form.img.data.filename),os.path.join(savepath1,extraname+form.img.data.filename))
                        newbook=Book(id=form.code_num.data,name=form.code_name.data,type=form.code_type.data,place="",timestamp=nowtime,belong=current_user.username,imgdire=extraname+form.img.data.filename)
                        db.session.add(newbook)
                        db.session.commit()
                    else:
                        newbook=Book(id=form.code_num.data,name=form.code_name.data,type=form.code_type.data,place="",timestamp=nowtime,belong=current_user.username,imgdire="")
                        db.session.add(newbook)
                        db.session.commit()
        else:
            flash(f"条码{form.code_num.data}已存在，添加失败！")
            return redirect(url_for("addcodepage"))
        flash("添加成功！")
        return redirect(url_for("addcodepage"))
    return render_template("addcodepage.html",form=form)

@app.route("/temp/<filename>")
def temp(filename):
    return send_from_directory(os.path.join(basedir,"temp"),filename)

@app.route("/code_img/<key>",methods=["POST","GET"])
def code_img(key):
    book=Book.query.filter_by(id=key).first()
    if book is None:
        flash("条码号不存在！")
        return redirect(url_for("root"))
    else:
        now=str(time.time())
        barcode_class=barcode.get_barcode_class("code128")
        temp_barcode=barcode_class(str(key),writer=CustomWriter())
        temp_barcode.save(os.path.join(basedir,"temp",now+str(key)))
        src=now+str(key)+".png"
    return render_template("code_img.html",imgsrc=url_for("temp",filename=src))

@app.route("/delete/<code_number>",methods=["POST","GET"])
def delete(code_number):
    global caption
    global code_num
    global code_type
    global code_place
    global code_name
    global time_stamp
    book=Book.query.filter_by(id=code_number).first()
    if book is None:
        flash("该项目不存在！")
        return redirect(url_for("root"))
    elif book.type=="容器":
        flag=False
        for i in Book.query.all():
            if i.type=="物品" and i.place==book.id:
                flash("该容器存在下属物品，请先移除该容器的所有下属物品！")
                flag=True
                break
        if not flag:
            try:
                os.remove(os.path.join(basedir,"static\\"+book.imgdire))
            except:
                pass
            db.session.delete(book)
            db.session.commit()
            caption="请扫描条码"
            code_num=""
            code_type=""
            code_place=""
            code_name=""
            time_stamp=""
            flash("移除成功！")
            return redirect(url_for("root"))
    else:
        try:
            os.remove(os.path.join(basedir,"static\\"+book.imgdire))
        except:
            pass
        db.session.delete(book)
        db.session.commit()
        caption="请扫描条码"
        code_num=""
        code_type=""
        code_place=""
        code_name=""
        time_stamp=""
        flash("移除成功！")
        return redirect(url_for("root"))
    return redirect(url_for("root"))

@app.route("/edit/<code_number>",methods=["POST","GET"])
def edit(code_number):
    book=Book.query.filter_by(id=code_number).first()
    form=EditForm()
    if book is None:
        return redirect(url_for("root"))
    else:
        if form.validate_on_submit():
            if book.type=="物品":
                if form.code_place.data!="":
                    book.name=form.code_name.data
                    book.place=form.code_place.data
                    if form.img.data.filename!="":
                        try:
                            os.remove(os.path.join(basedir,"static",book.imgdire))
                        except:
                            pass
                        nowtime=str(time.time())
                        form.img.data.save(os.path.join(basedir,"static",nowtime+form.img.data.filename))
                        book.imgdire=nowtime+form.img.data.filename
                    db.session.add(book)
                    db.session.commit()
                else:
                    flash("输入有误！")
                    return redirect(url_for("root"))
            else:
                flash("不支持编辑容器类型！")
                return redirect(url_for("root"))
    return render_template("editpage.html",form=form,code_num=code_number)

@app.route("/detail/<code_number>",methods=["POST","GET"])
def detail(code_number):
    dic={}
    book=Book.query.filter_by(id=code_number).first()
    if book is None:
        flash("404 Not Found")
    elif book.type!="容器":
        return redirect(url_for("detail_a",code_number=code_number))
    else:
        books=Book.query.filter_by(place=code_number).all()
        for i in books:
            dic[i.id]=i.name
    return render_template("detail.html",contains=dic,container_name=book.name,code_number=code_number)

@app.route("/detail_a/<code_number>",methods=["POST","GET"])
def detail_a(code_number):
    dic={}
    item=Book.query.filter_by(id=code_number)
    if item is None:
        flash("没有该物品！")
    else:
        item=Book.query.filter_by(id=code_number).first()
        placename=Book.query.filter_by(id=item.place).first()
        dic["id"]=item.id
        dic["name"]=item.name
        dic["type"]=item.type
        dic["timestamp"]=item.timestamp
        dic["place"]=placename.name
        dic["imgdire"]=item.imgdire
        dic["belong"]=item.belong
        dic["placeid"]=item.place
    return render_template("detail_a.html",data=dic)

@app.route("/generate")
def generate_code():
    flag=code_generate.generate()
    if not flag:
        flash("打印失败！请检查打印机绑定情况！")
    return redirect(url_for("root"))

@app.route("/cleanpage")
def cleanpage():
    global relist
    relist={}
    return redirect(url_for("root"))

@app.route("/allitems")
#绘制树状图
def allitems():
    allcontainers=Book.query.filter_by(type="容器").all()
    retlist={
        "name":"家",
        "value":"#",
        "children":[]
    }
    for container in allcontainers:
        allbelongitems=Book.query.filter_by(type="物品",place=container.id).all()
        retlist["children"].append({"name":container.name,"value":url_for("detail",code_number=container.id),"children":[]})
        current_idx=retlist["children"].index({"name":container.name,"value":url_for("detail",code_number=container.id),"children":[]})
        for item in allbelongitems:
            #此处很复杂，防止以后忘了：根节点“家” → 查询容器 → 添加容器下属物品进入子节点
            retlist["children"][current_idx]["children"].append({"name":item.name,"value":url_for("detail_a",code_number=item.id)})
    return render_template("allitems.html",data=json.dumps(retlist))

@app.route("/allusers")
def allusers():
    allusers=User.query.all()
    retlist=[]
    for i in allusers:
        ret={}
        ret["username"]=i.username
        ret["timestamp"]=i.timestamp
        ret["user_id"]=i.id
        retlist.append(ret)
    return render_template("allusers.html",relist_users=retlist)

@app.route("/detail_u/<user_id>")
def detail_u(user_id):
    nowuser=User.query.filter_by(id=user_id).first()
    return render_template("detail_u.html",nowuser=nowuser,itemslist=Book.query.all())

@app.route("/register",methods=["POST","GET"])
def registerpage():
    form=RegisterForm()
    if form.validate_on_submit():
        u=User.query.filter_by(username=form.username.data).first()
        nowtime=time.strftime("%Y-%m-%d %H:%M:%S")
        if u is None:
            ph=generate_password_hash(form.password.data)
            newuser=User(username=form.username.data,password=ph,have_email=False,email="",timestamp=nowtime)
            db.session.add(newuser)
            db.session.commit()
            flash("注册成功，请登录！")
            return redirect(url_for("loginpage"))
        else:
            flash("当前用户已存在，请直接登录！")
            return redirect(url_for("loginpage"))
    return render_template("register.html",form=form)

@app.route("/login",methods=["POST","GET"])
def loginpage():
    form=LoginForm()
    if form.validate_on_submit():
        u=User.query.filter_by(username=form.username.data).first()
        if u is None:
            u1=User.query.filter_by(email=form.username.data).first()
            if u1 is None:
                flash("用户不存在！")
            else:
                if check_password_hash(u1.password,form.password.data):
                    login_user(u1,form.rememberme.data)
                    next=request.args.get("next")
                    if next is None or not next.startswith("/"):
                        return redirect(url_for("root"))
                    return redirect(next)
                else:
                    flash("密码错误！")
        else:
            if check_password_hash(u.password,form.password.data):
                login_user(u,form.rememberme.data)
                next=request.args.get("next")
                if next is None or not next.startswith("/"):
                    return redirect(url_for("root"))
                return redirect(next)
            else:
                flash("密码错误！")
    return render_template("login.html",form=form)

@app.route("/myinfo",methods=["POST","GET"])
@login_required
def myinfopage():
    form=RedirectForm()
    if form.validate_on_submit():
        return redirect(url_for("emailpage"))
    return render_template("myinfo.html",currentuser=current_user,form=form,relist=Book.query.all())

@app.route("/email",methods=["POST","GET"])
@login_required
def emailpage():
    form=EmailForm()
    if current_user.have_email:
        flash("您已绑定过邮箱！")
        return redirect(url_for("root"))
    if form.validate_on_submit():
        s=Serializer(app.config["SECRET_KEY"].encode())
        sdata=s.dumps({"confirm":current_user.id})
        msg=Message("[家庭物品管理系统]邮箱绑定",sender="家庭助理 <notehelper2023@163.com>",recipients=[form.emailadd.data])
        msg.body=render_template("email.txt",username=current_user.username,token=sdata)
        mail.send(msg)
        flash("确认邮件已发送，请检查您的收件箱")
        current_user.email=form.emailadd.data
        db.session.add(current_user)
        db.session.commit()
    return render_template("email.html",form=form)

@app.route("/confirm/<token>",methods=["POST","GET"])
@login_required
def confirm(token):
    s=Serializer(app.config["SECRET_KEY"].encode())
    try:
        data=s.loads(token,max_age=1800)
    except:
        flash("验证失败！")
        return redirect(url_for("root"))
    if data.get("confirm")!=current_user.id:
        flash("验证失败！")
        return redirect(url_for("root"))
    current_user.have_email=True
    db.session.add(current_user)
    db.session.commit()
    flash("验证成功！")
    return redirect(url_for("myinfopage"))

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("root"))

@app.route("/")
def toppage():
    count=len(Book.query.all())
    usercount=len(User.query.all())
    return render_template("toppage.html",count=count,usercount=usercount)

@app.route("/statistics")
def statistics():
    users=User.query.all()
    items=Book.query.all()
    chart1=pygal.Bar(title="各用户拥有项目数")
    unamelist=[]
#    result={}
    for i in users:
        current_container_count=0
        current_book_count=0
        unamelist.append(i.username)
        for j in items:
            if j.belong==i.username:
                if j.type=="容器":
                    current_container_count+=1
                else:
                    current_book_count+=1
#        result[i.username]=str(current_container_count)+";"+str(current_book_count)
        chart1.add(i.username,[current_container_count,current_book_count])
    chart1.x_labels=["容器","物品"]
    chart1.config.print_values=True
    chart1.config.print_values_position="top"
    chart1.render_to_file(os.path.join(basedir,"static","chart1.svg"))
    chart1.render_to_file(os.path.join(basedir,"_internal","static","chart1.svg"))
    return render_template("statistics.html")


if __name__=="__main__":
    app.run(host="0.0.0.0",port="5000")