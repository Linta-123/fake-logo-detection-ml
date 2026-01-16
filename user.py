from flask import *
from database import *
import uuid
from newpredict import *
from ss import *

user=Blueprint('user',__name__)

@user.route("/user_home")
def user_home():
	return render_template("user_home.html")
@user.route("/user_complaint",methods=['get','post'])
def user_complaint():
	data={}
	if "submit" in request.form:
		u=request.form['complaint']
		q="insert into complaint values(null,'%s','%s','pending',curdate())" %(session['uid'],u)
		insert(q)
		return redirect(url_for("user.user_complaint"))
	q="Select * from complaint where user_id='%s'" %(session['uid'])
	res=select(q)
	data['cmp']=res

	return render_template("user_complaint.html",data=data)
@user.route("/user_predict_image",methods=['get','post'])
def user_predict_image():
	data={}
	q="select * from imageout where user_id='%s'" %(session['uid'])
	res=select(q)
	data['out']=res
	if "ss" in request.form:
		igs=request.files['images']
		path="static/upload_img/"+str(uuid.uuid4())+igs.filename
		igs.save(path)
		output=predictss(path)
		q="insert into 	imageout values(null,'%s','%s','%s')" %(session['uid'],path,output)
		insert(q)
		return redirect(url_for("user.user_predict_image")) 
	return render_template("user_predict_image.html",data=data)


@user.route("/user_product_analysis",methods=['get','post'])
def user_product_analysis():
	data={}
	if "ss" in request.form:
		product_url=request.form['link']
		print(product_url)
		oo=predictreviews(product_url)
		print(oo)
		data['oo']=oo
	return render_template("user_product_analysis.html",data=data)

@user.route("/user_text_analysis",methods=['get','post'])
def user_text_analysis():
	data={}
	if "ss" in request.form:
		text=request.form['textfile']
		print(text)
		oo=predictsenti(text)
		print(oo)
		data['text']=text
		data['out']=oo
	return render_template("user_text_analysis.html",data=data)
