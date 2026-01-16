from flask import *
from database import *

admin=Blueprint('admin',__name__)

@admin.route("/admin_home")
def admin_home():
	return render_template("admin_home.html")


@admin.route("/admin_complaints",methods=['get','post'])
def admin_complaints():
	data={}
	q="select * from complaint inner join user using (user_id)"
	res=select(q)
	print(res)
	data['cmps']=res

	i=1

	for row in res:
		print(row['complaint_id'])
		if "reply"+str(i) in request.form:
			# print("Haiiii "+str(i))
			replys=request.form['txt'+str(i)]
			q="update complaint set reply='%s' where complaint_id='%s'" %(replys,row['complaint_id'])
			print(q)
			update(q)
			return redirect(url_for("admin.admin_complaints"))
		i=i+1
	return render_template("admin_complaints.html",data=data)

@admin.route('/admin_view_user')
def admin_view_user():
	data={}
	q="select * from user"
	data['view']=select(q)
	return render_template('admin_view_user.html',data=data)