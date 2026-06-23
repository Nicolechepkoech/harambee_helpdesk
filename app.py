from flask import Flask,render_template,redirect,url_for,request,flash

from datetime import timedelta

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from models import db,login_manager

from models.user import User

from models.ticket import Ticket

from models.technician import Technician

from models.inventory import EquipmentInventory

from flask_mail import Mail, Message

from itsdangerous import URLSafeTimedSerializer



app = Flask(__name__)


app.config["SECRET_KEY"] = "harambee_secret"

app.config["REMEMBER_COOKIE_DURATION"] = timedelta(days=30)


app.config["SQLALCHEMY_DATABASE_URI"] = (
    "postgresql://postgres:0000@localhost/harambee_helpdesk"
)


app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False



db.init_app(app)

login_manager.init_app(app)



@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True

app.config['MAIL_USERNAME'] = 'harambeeict010@gmail.com'
app.config['MAIL_PASSWORD'] = 'dberyzsjwrqfuqya'

mail = Mail(app)

serializer = URLSafeTimedSerializer("your_secret_key")

@app.route("/")
def home():

    return render_template("home.html")



@app.route("/register",methods=["GET","POST"])
def register():


    if request.method=="POST":


        user = User(

            username=request.form["username"],

            email=request.form["email"],

            role="staff"

        )


        user.set_password(
            request.form["password"]
        )


        db.session.add(user)

        db.session.commit()


        flash(
            "Account created",
            "success"
        )


        return redirect(
            url_for("login")
        )


    return render_template(
        "register.html"
    )




@app.route("/login",methods=["GET","POST"])
def login():


    if request.method=="POST":


        user = User.query.filter_by(

            email=request.form["email"]

        ).first()



        if user and user.check_password(

            request.form["password"]

        ):

            remember = "remember" in request.form

            login_user(
                user,
                remember=remember
            )

            if user.role == "admin":

                return redirect(
                    url_for("admin_tickets")
                )


            else:

               return redirect(
                url_for("dashboard")
            )


        flash(
            "Invalid login",
            "danger"
        )



    return render_template(
        "login.html"
    )

@app.route('/forgot_password', methods=['GET','POST'])
def forgot_password():

    if request.method == "POST":

        email = request.form['email']


        token = serializer.dumps(
            email,
            salt='password-reset'
        )


        reset_link = url_for(
            'reset_password',
            token=token,
            _external=True
        )


        msg = Message(
            "ICT Help Desk Password Reset",
            sender=app.config['MAIL_USERNAME'],
            recipients=[email]
        )


        msg.body = f"""
Hello,

You requested to reset your ICT Help Desk password.

Click this link to create a new password:

{reset_link}


If you did not request this, ignore this email.

ICT Help Desk System
"""


        mail.send(msg)


        return "Password reset link sent successfully. Check your email."


    return render_template("forgot_password.html")

@app.route('/reset_password/<token>', methods=['GET','POST'])
def reset_password(token):

    try:

        email = serializer.loads(
            token,
            salt='password-reset',
            max_age=3600
        )


    except:

        return "Link expired"


    if request.method=="POST":

        password=request.form['password']


        # update password in database here


        return "Password updated successfully"


    return render_template(
        "reset_password.html"
    )


@app.route('/inventory', methods=['GET','POST'])
def inventory():

    if request.method=="POST":


        staff_name=request.form['staff_name']

        designation=request.form['designation']

        office=request.form['office_number']

        device=request.form['device_type']

        serial=request.form['serial_number']

        model=request.form['model']

        condition=request.form['condition']



        # save to database here



        return "Inventory submitted successfully"



    return render_template(
        "inventory.html"
    )



@app.route("/dashboard")
@login_required
def dashboard():

    tickets = Ticket.query.filter_by(
        user_id=current_user.id
    ).all()


    return render_template(
        "dashboard.html",
        username=current_user.username,
        tickets=tickets,
        current_user=current_user
    )




@app.route("/admin/tickets")
@login_required
def admin_tickets():

    if current_user.role != "admin":

        flash("Access denied. Admins only.")

        return redirect(url_for("dashboard"))

    search = request.args.get("search")

    status_filter = request.args.get("status")

    tickets = Ticket.query

    if search:
        tickets = tickets.filter(
            Ticket.staff_name.ilike(f"%{search}%")
        )

    if status_filter:
        tickets = tickets.filter_by(
            status=status_filter
        )

    tickets = tickets.all()

    technicians= Technician.query.all()


    total = Ticket.query.count()


    pending = Ticket.query.filter_by(
        status="Pending"
    ).count()


    in_progress = Ticket.query.filter_by(
        status="In Progress"
    ).count()


    resolved = Ticket.query.filter_by(
        status="Resolved"
    ).count()


    closed = Ticket.query.filter_by(
        status="Closed"
    ).count()

    new_tickets = Ticket.query.filter_by(
        status="Pending"
    ).count()


    return render_template(

        "admin_tickets.html",

        tickets=tickets,

        technicians= technicians,

        total=total,

        pending=pending,

        in_progress=in_progress,

        resolved=resolved,

        closed=closed,

        new_tickets=new_tickets

    )




@app.route("/admin/reports")
@login_required
def reports():

    if current_user.role != "admin":

        flash("Access denied. Admins only.")

        return redirect(url_for("dashboard"))


    total_tickets = Ticket.query.count()

    internal_issues = Ticket.query.filter_by(
        issue_type="Internal"
    ).count()

    external_issues = Ticket.query.filter_by(
        issue_type="External"
    ).count()

    pending = Ticket.query.filter_by(
        status="Pending"
    ).count()

    resolved = Ticket.query.filter_by(
        status="Resolved"
    ).count()

    assigned = Ticket.query.filter(
        Ticket.assigned_technician != None
    ).count()

    unassigned = Ticket.query.filter(
        Ticket.assigned_technician == None
    ).count()

    technicians = Technician.query.count()

    return render_template(
        "reports.html",
        total_tickets=total_tickets,
        internal_issues=internal_issues,
        external_issues=external_issues,
        pending=pending,
        resolved=resolved,
        assigned=assigned,
        unassigned=unassigned,
        technicians=technicians
    )



@app.route("/admin/update_ticket/<int:ticket_id>", methods=["POST"])
@login_required
def update_ticket(ticket_id):

    if current_user.role != "admin":
        flash("Access denied. Admins only.")
        return redirect(url_for("dashboard"))

    ticket = Ticket.query.get_or_404(ticket_id)

    ticket.status = request.form["status"]
    ticket.solution = request.form["solution"]
    ticket.assigned_technician = request.form["technician"]

    db.session.commit()

    flash("Ticket updated successfully!", "success")

    return redirect(url_for("admin_tickets"))

@app.route("/create_ticket",methods=["GET","POST"])
@login_required
def create_ticket():



    if request.method=="POST":


        ticket = Ticket(


            staff_name=request.form["staff_name"],


            office_number=request.form["office_number"],


            department=request.form["department"],


            issue_type=request.form["issue_type"],


            category=request.form["category"],


            priority=request.form["priority"],


            issue_description=request.form["issue_description"],


            user_id=current_user.id

        )



        db.session.add(ticket)


        db.session.commit()



        flash(
            "Ticket submitted",
            "success"
        )


        return redirect(
            url_for("dashboard")
        )



    return render_template(
        "create_ticket.html"
    )





@app.route("/logout")
@login_required
def logout():


    logout_user()


    return redirect(
        url_for("login")
    )





if __name__=="__main__":


    with app.app_context():

        db.create_all()


    app.run(debug=True)