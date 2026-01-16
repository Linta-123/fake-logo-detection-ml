from public import *
import qrcode
import smtplib
from email.mime.text import MIMEText
from flask_mail import Mail
import uuid
from newpredict import *
from ss import *


api=Blueprint('api',__name__)


@api.route('/login')
def logins():
	data={}
	u=request.args['username']
	p=request.args['password']
	q1="select * from login where username='%s' and `password`='%s'"%(u,p)
	print(q1)
	res=select(q1)
	if res:
		data['data']=res
		data['status']='success'
	else:
		data['status']='failed'
	return str(data)

@api.route('/view_out')
def view_out():
    data={}
    lid=request.args['log_id']
    rating=""
    q="select * from imageout where user_id=(select user_id from user where login_id='%s')" %(lid)
    res=select(q)
    print(res)
    data['out']=res

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'
    data['method']='view_out'
    return str(data)



from keras import backend as K
@api.route('/user_prediction',methods=['get','post'])
def user_prediction():
    K.clear_session()

    data={}
    lid=request.form['log_id']
    image=request.files['image']
    path="static/upload_img/"+str(uuid.uuid4())+image.filename
    image.save(path)
    output=predictss(path)
    print("00000000000000000000000000")
    print(output)
    q="insert into 	imageout values(null,(select user_id from user where login_id='%s'),'%s','%s')" %(lid,path,output)
    insert(q)
    print(q)
    data['status']='success'
    data['method']="user_prediction"
    return str(data)


@api.route('/UserUploadlink')
def UserUploadlink():
    data={}
    product_url=request.args['link']
    print(product_url)
    oo,ss=predictreviews(product_url)
    print(oo,"ppppppppppppppppppppppppppppppppppppppppp")
    print(ss,"eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
    data['data']=oo
    data['ss']=ss
    data['status']='success'
    data['method']='UserUploadlink'
    return str(data)


@api.route('/view_complaint')
def view_complaint():
    data={}
    lid=request.args['log_id']
    z="select * from complaint where user_id= (select user_id from user where login_id='%s')"%(lid)
    res=select(z)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'
    data['method']="view_complaint"
    return str(data)


@api.route("/Customer_send_complaint")
def Customer_send_complaint():
    complaint=request.args['complaint']
    lid=request.args['log_id']
    data={}

    q="insert into complaint values (null,(select user_id from user where login_id='%s'),'%s','pending',curdate())"%(lid,complaint)
    insert(q)
    data['status']="success"
    data['method']="Customer_send_complaint"
    return str(data)




@api.route("/Customer_registration")
def reg():
    data={}

    fname=request.args['fname']
    lname=request.args['lname']
    place=request.args['place']
    phone=request.args['phone']
    email=request.args['email']
    username=request.args['uname']
    password=request.args['pass']

    q="select * from login where username='%s'"%(username)
    rep=select(q)

    if rep:
        data['status']='duplicate'
    else:
        q="insert into `login` values(NULL,'%s','%s','user') "%(username,password)
        ref=insert(q)
        v="insert into `user` values(NULL,'%s','%s','%s','%s','%s','%s') "%(ref,fname,lname,place,phone,email)
        insert(v)
        data['status']='success'
    data['method']="register"
    return str(data)
