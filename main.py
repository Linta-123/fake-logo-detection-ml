from flask import *
from public import public
from admin import admin
from user import user
from api import api

app=Flask(__name__)
app.secret_key="ABC"
app.register_blueprint(public)
app.register_blueprint(admin,url_prefix="/admin")
app.register_blueprint(user,url_prefix="/user")
app.register_blueprint(api,url_prefix="/api")
app.run(debug=True,port=8450,host="0.0.0.0")