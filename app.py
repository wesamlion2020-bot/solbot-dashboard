import os,json,secrets
from flask import Flask,render_template,request,jsonify,redirect,session
from dotenv import load_dotenv
load_dotenv()
app=Flask(__name__); app.secret_key=os.getenv("FLASK_SECRET_KEY",secrets.token_hex(32))
API_KEY=os.getenv("BOT_API_KEY","")
DB=os.getenv("CONFIG_FILE","settings.json")
DEFAULT={"embeds":True,"embed_color":"#D4AF37","embed_title":"SOL SYSTEM","embed_footer":"SOL SYSTEM • V4 PRO","timestamp":True,
"commands":{"help":{"enabled":True},"ping":{"enabled":True},"ban":{"enabled":True},"kick":{"enabled":True},"clear":{"enabled":True},"serverinfo":{"enabled":True},"userinfo":{"enabled":True},"coinflip":{"enabled":True},"eightball":{"enabled":True},"ticket":{"enabled":True}},
"automod":{"anti_spam":False,"anti_links":False,"anti_invites":False,"anti_raid":False},
"welcome":{"enabled":False,"channel_id":0,"message":"Welcome {user} to {server}!"},
"logs":{"enabled":False,"channel_id":0},"tickets":{"enabled":False},"leveling":{"enabled":False},"economy":{"enabled":False},"temp_voice":{"enabled":False},"permissions":{}}
def read():
 try:return {**DEFAULT,**json.load(open(DB))}
 except:return DEFAULT.copy()
def save(c): json.dump(c,open(DB,"w"),indent=2)
@app.route("/")
def home(): return render_template("index.html",config=read())
@app.route("/save",methods=["POST"])
def save_settings():
 c=read(); d=request.json or {}
 for k in ["embeds","embed_color","embed_title","embed_footer","timestamp"]: 
  if k in d:c[k]=d[k]
 for group in ["automod","welcome","logs","tickets","leveling","economy","temp_voice","commands","permissions"]:
  if group in d:c[group]=d[group]
 save(c); return jsonify({"ok":True,"message":"Saved. Bot syncs within about 15 seconds."})
@app.route("/api/bot/config")
def bot_config():
 if not API_KEY or request.headers.get("X-BOT-KEY")!=API_KEY:return jsonify({"error":"unauthorized"}),401
 return jsonify(read())
@app.route("/health")
def health():return jsonify({"ok":True})
if __name__=="__main__":app.run(host="0.0.0.0",port=int(os.getenv("PORT",5000)))
