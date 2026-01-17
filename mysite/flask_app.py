#Supreme God bless my project...... A very simple Flask Hello World app for you to get started with...
#from flask_login import current_user, login_required, login_user, LoginManager, logout_user, UserMixin
from flask import Flask, render_template,request, redirect,url_for,flash
from flask_sqlalchemy import SQLAlchemy
#from flask_migrate import Migrate
#from sqlalchemy.sql import select

app = Flask(__name__)
app.config["DEBUG"]=True
app.config['SECRET_KEY']="random string"
SQLALCHEMY_DATABASE_URI="mysql+mysqlconnector://{username}:{password}@{hostname}/{databasename}".format(
    username="palina",
    password="29dec1952",
    hostname="palina.mysql.pythonanywhere-services.com",
    databasename="palina$bimola",
)
app.config["SQLALCHEMY_DATABASE_URI"]=SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_POOL_RECYCLE"]=299
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
#app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db=SQLAlchemy(app)
#migrate=Migrate(app,db)
class Students(db.Model):
   __tablename__='students'
   id = db.Column('id',db.Integer, primary_key = True)
   add_id = db.Column(db.Integer)
   name = db.Column(db.String(30))
   aadhaar=db.Column(db.Integer)
   pen=db.Column(db.Integer)
   dob = db.Column(db.DATE)
   doa = db.Column(db.DATE)
   lastschool = db.Column(db.String(30))
   classadd = db.Column(db.String(3))
   fathername = db.Column(db.String(30))
   #add_ids=db.relationship('Fee_entry', backref='students', lazy=True)
   add_idy=db.relationship('Year', backref='students', lazy=True)

class Fee_entry(db.Model):
    __tablename__='fee_entry'
    id=db.Column('id',db.Integer,autoincrement=True, primary_key = True)
    year_id = db.Column(db.Integer, db.ForeignKey('year.id'))
#   add_id=db.column(db.Integer)
    jan = db.Column(db.DATE)
    feb = db.Column(db.DATE)
    mar = db.Column(db.DATE)
    apr = db.Column(db.DATE)
    may = db.Column(db.DATE)
    jun = db.Column(db.DATE)
    hf = db.Column(db.DATE)
    jul = db.Column(db.DATE)
    aug = db.Column(db.DATE)
    sep = db.Column(db.DATE)
    oct = db.Column(db.DATE)
    nov = db.Column(db.DATE)
    ae = db.Column(db.DATE)
    decb = db.Column(db.DATE)
    #,db.ForeignKey('year.add_id'))
   # add_id = db.Column(db.Integer, db.ForeignKey('students.add_id'))

class Year(db.Model):
    __tablename__='year'
    id=db.Column('id', db.Integer,primary_key= True)
    thisyear=db.Column(db.Integer)
    thisclass=db.Column(db.String(3))
    add_id=db.Column(db.Integer, db.ForeignKey('students.add_id'))
    f=db.relationship('Fee_entry', backref='year', lazy=True)

@app.route("/renewal",methods=['GET','POST'])
def renewal():
    if request.method=="POST":
            year=Year(add_id=request.form['add_id'],thisyear=request.form['thisyear'],thisclass=request.form['thisclass'])
            db.session.add(year)
           # db.session.commit()
           # u1 = Students(add_id=request.form['add_id'])
           # a1 = Fee_entry()
            b1 = Fee_entry()
           # print(u1.addresses)
            #print(a1.user)

          #  student.add_ids.append(a1)
            year.f.append(b1)
           # db.session.add(u1)
            #db.session.flush()
           # db.session.add(student)
            db.session.commit()
            flash('Records have been entered successfully')
    return render_template('renewal.html')
@app.route("/fee_entry1",methods=['GET','POST'])
def fee_entry1():
    error=''
    try:
        if request.method=="POST":
            if not request.form['add_id'] and not request.form['name'] and not request.form['thisclass']:
                flash('ihhh m here')
                thisyear=request.form['thisyear']
                return redirect(url_for('feesentry',fyear=thisyear))
            if not request.form['name'] and not request.form['thisclass']:
                flash('i mbbbb here')
                thisyear=request.form['thisyear']
                addid=request.form['add_id']
                return redirect(url_for('feesentryaddid',faddid=addid,fyear=thisyear))
            if not request.form['add_id'] and not request.form['thisclass']:
                flash('i m here')
                thisyear=request.form['thisyear']
                name=request.form['name']
                return redirect(url_for('feesentryforyearandname',fyear=thisyear,fname=name))
            if not request.form['add_id'] and not request.form['name']:
                thisyear=request.form['thisyear']
                thisclass=request.form['thisclass']
                return redirect(url_for("feesentryforyearandclass",fyear=thisyear,fclass=thisclass))
        else:
            return render_template("fee_entry1.html")
    except Exception as e:
        flash(e)
        return render_template("fee_entry1.html", error = error)

@app.route("/")
def homepage():
    return render_template("homepage.html",students=Students.query.all())
@app.route('/studentquery')
def studentquery():
    return render_template("studentquery.html",students=Students.query.all())
@app.route('/feequery')
def feequery():
    return render_template("feequery.html",fee_query=Fee_entry.query.join(Year).add_columns(Year.add_id,Fee_entry.jan).all())
    #all())

@app.route("/feesentry/<fyear>",methods=['GET','POST'])
def feesentry(fyear):
    flash('inside feesentry')
    if request.method == "POST":
       flash('inside post')
       if not request.form['add_id']:
          flash('Please enter addmission id','error')
       else:
            flash('record has been successfully added')
            db.session.query(Fee_entry).filter(Fee_entry.year_id == request.form['year_id']).update({Fee_entry.jan: request.form['jan'],Fee_entry.feb:request.form['feb'],Fee_entry.mar: request.form['mar'],Fee_entry.apr: request.form['apr'],Fee_entry.may:request.form['may'],Fee_entry.jun: request.form['jun'],Fee_entry.hf: request.form['hf'],Fee_entry.jul:request.form['jul'],Fee_entry.aug: request.form['aug'],Fee_entry.sep: request.form['sep'],Fee_entry.oct:request.form['oct'],Fee_entry.nov: request.form['nov'],Fee_entry.ae: request.form['ae'],Fee_entry.decb:request.form['decb'],})
            db.session.commit()
    else:
        return render_template('feesentry.html',fee=Fee_entry.query.join(Year).filter(Year.thisyear==fyear).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
   # else if fname is not null:
    #    return render_template('feesentry.html',fee=Fee_entry.query.join(Year).filter(Students.name==fname).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
    return render_template('fee_entry1.html')
@app.route("/feesentryaddid/<faddid>/<fyear>",methods=['GET','POST'])
def feesentryaddid(faddid,fyear):
    flash('inside feesentryaddid')
    if request.method == "POST":
       flash('inside post')
       if not request.form['add_id']:
          flash('Please enter addmission ooooid','error')
       else:
          flash('record has been successfully added')
          db.session.query(Fee_entry).filter(Fee_entry.year_id == request.form['year_id']).update({Fee_entry.jan: request.form['jan'],Fee_entry.feb:request.form['feb'],Fee_entry.mar: request.form['mar'],Fee_entry.apr: request.form['apr'],Fee_entry.may:request.form['may'],Fee_entry.jun: request.form['jun'],Fee_entry.hf: request.form['hf'],Fee_entry.jul:request.form['jul'],Fee_entry.aug: request.form['aug'],Fee_entry.sep: request.form['sep'],Fee_entry.oct:request.form['oct'],Fee_entry.nov: request.form['nov'],Fee_entry.ae: request.form['ae'],Fee_entry.decb:request.form['decb'],})
          db.session.commit()
    else:
        #select *from fee_entry where year_id==(select id from year where year=request.form['fyear'] and addid=request.form[addid]))
        #return render_template('feesentryaddid.html',fee=Fee_entry.query.filter(Fee_entry.year_id==Year.id,Year.thisyear==fyear,Year.add_id==faddid).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
        return render_template('feesentryaddid.html',fee=Fee_entry.query.filter(Fee_entry.year_id==Year.id,Year.thisyear==fyear,Year.add_id==faddid).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
        #filter(Year.thisyear==fyear,Year.add_id==faddid,Year.id==Fee_entry.year_id).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
   # else if fname is not null:
    #    return render_template('feesentry.html',fee=Fee_entry.query.join(Year).filter(Students.name==fname).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
    return render_template('fee_entry1.html')

@app.route("/feesentryforyearandclass/<fyear>/<fclass>",methods=['GET','POST'])
def feesentryforyearandclass(fyear,fclass):
    if request.method == "POST":
       flash('ggggggg')
       if not request.form['add_id']:
          flash('Please enter addmission id','error')
          flash('record has been successfully added')
          db.session.query(Fee_entry).filter(Fee_entry.year_id == request.form['year_id']).update({Fee_entry.jan: request.form['jan']})
          db.session.commit()
    else:
        return render_template('feesentryforyearandclass.html',fee=Fee_entry.query.filter(Year.thisyear==fyear,Year.thisclass==fclass,Year.id==Fee_entry.year_id).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
    return render_template('feesentry.html')
@app.route("/feesentryforyearandname/<fyear>/<fname>",methods=['GET','POST'])
def feesentryforyearandname(fyear,fname):
    flash('inside feesentryforyearandname')
    if request.method == "POST":
       flash('ggggggg')
       if not request.form['add_id']:
          flash('Please enter addmission id','error')
          flash('record has been successfully added')
          db.session.query(Fee_entry).filter(Fee_entry.year_id == request.form['year_id']).update({Fee_entry.jan: request.form['jan']})
          db.session.commit()
    else:
        #addid=Students.query.filter(Students.name == fname).add_columns(Students.add_id)
        return render_template('feesentryforyearandname.html',fee=Fee_entry.query.filter(Students.name==fname,Year.thisyear==fyear,Year.add_id==Students.add_id).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
        #join(Year,Students,Year.add_id==Students.query(Students.add_id).filter(Students.name==fname)).filter(Year.thisyear==fyear)
        #return render_template('feesentryforyearandname.html',fee=Fee_entry.query(Students,Year,addid).join(Year,Students).filter(Year.add_id==Students.query.filter(Students.name==fname).add_columns(Students.add_id).first().subquery() and Year.thisyear==f).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))

        #return render_template('feesentryforyearandname.html',fee=Fee_entry.query(Fee_entry).all())#join(Year).filter(Year.thisyear==f).join(Students).filter(Students.name==fname).add_columns(Fee_entry.year_id,Year.add_id,Fee_entry.jan,Fee_entry.feb,Fee_entry.mar,Fee_entry.apr,Fee_entry.may,Fee_entry.jun,Fee_entry.hf,Fee_entry.jul,Fee_entry.aug,Fee_entry.sep,Fee_entry.oct,Fee_entry.nov,Fee_entry.ae,Fee_entry.decb))
    return render_template('feesentry.html')

@app.route('/entry',methods=['GET','POST'])
def entry():
    if request.method=='POST':
        if not request.form['add_id'] or not request.form['name'] or not request.form['dob'] or not request.form['classadd'] or not request.form['fathername']:
            flash ('PLease enter all the fields','error')
        else:
            record=Students.query.filter(Students.add_id==request.form['add_id']).first()
            if record==None:
                student=Students(add_id=request.form['add_id'],name=request.form['name'],aadhaar=request.form['aadhaar'],pen=request.form['pen'],dob=request.form['dob'],doa=request.form['doa'] ,lastschool=request.form['lastschool'] , classadd=request.form['classadd'] ,fathername=request.form['fathername'])
                db.session.add(student)
                db.session.commit()
                b1 = Year()
                student.add_idy.append(b1)
                db.session.commit()
                flash('Record has been successfully added')
                return redirect(url_for('entry'))
            else:
                flash('addid already exists')
                return redirect(url_for('entry'))
    return render_template('entry.html')
"""class User(UserMixin):
    def __init__(self,username,password_hash):
        self.username=username
        self.password_hash=password_hash
    def check_password(self,password):
        return check_password_hash(self.password_hash,password)
    def get_id(self):
        return self.username
all_users={
    "admin":User("admin",generate_password_hash("secret")),
    "bob":User("bob",generate_password_hash("less-secret")),
    "caroline":User("caroline",generate_password_hash("completely-secret")),
}
@login_manager.user_loader
def load_user(user_id):
    return all_users.get(user_id)

@app.route("/login/", methods=["GET","POST"])
def login():
    if request.method=="GET":
        return render_template("login_page.html", error=False)
    username=request.form["username"]
    if username not in all_users:
        return render_template("login_page.html",error=True)
    user=all_users[username]
    if not user.check_password(request.form["password"]):
        return render_template("login_page.html",error=True)
    login_user(user)
    return redirect(url_for('index'))
@app.route("/logout/")
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))
"""