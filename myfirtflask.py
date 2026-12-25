
from flask import Flask,  flash, redirect, request, render_template, make_response, url_for, jsonify
import json
import sys
#import pandas as pd

app = Flask(__name__)

@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Sirikorn"

@app.route("/aiprototype")
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""


# ---------------------------------------------------------------
# ข้อมูล CV ของ Sirikorn  (แก้ไขข้อมูลตรงนี้ที่เดียว หน้าเว็บจะเปลี่ยนตาม)
# ช่องที่มี  # TODO  คือข้อมูลที่ยังเดา/เว้นไว้ ให้แก้เป็นข้อมูลจริง
# ---------------------------------------------------------------
CV_DATA = {
    "name": "Sirikorn",                      # TODO ใส่นามสกุล
    "pronouns": "",                          # TODO ใส่ได้ถ้าต้องการ เช่น "She/Her" (เว้นว่าง = ไม่แสดง)
    "headline": "Statistics Student @ Khon Kaen University | AI Prototype Developer | Python • Flask • Data Analysis",
    "location": "Khon Kaen, Thailand",
    "connections": "50+",                    # TODO
    "open_to_work": True,
    "photo": "img/profile.png",              # รูปโปรไฟล์ (อยู่ใน static/img/)  ใส่ None ถ้าไม่ใช้รูป
    "banner": "img/banner.jpg",              # รูปแบนเนอร์ (อยู่ใน static/img/) ขนาดแนะนำ 1584x396 px
    "contact": {
        "email": "your.email@kkumail.com",   # TODO
        "github": "github.com/your-username",# TODO
        "profile_url": "/sirikornCV",
    },
    "about": (
        "I am a student at the Department of Statistics, Khon Kaen University, "
        "interested in turning data and statistical models into working AI prototypes. "
        "In the AI Prototype course I build web applications with Python and Flask, "
        "connecting front-end pages (HTML, CSS, JavaScript) to back-end logic so that "
        "models and analyses can be used by real people. "
        "I enjoy learning new tools, working with data, and sharing results in a clear, visual way."
    ),
    "experience": [
        {
            "title": "AI Prototype Developer (Course Project)",
            "company": "Department of Statistics, Khon Kaen University",
            "type": "Project",
            "period": "2026 – Present",
            "location": "Khon Kaen, Thailand",
            "logo": "KKU",
            "points": [
                "Built a Flask web application with multiple routes (/, /aiprototype, /sirikornCV).",
                "Designed a LinkedIn-style CV page using Flask templates, CSS and JavaScript.",
                "Practised running and debugging a Python web server on a custom port.",
            ],
            "skills": ["Python", "Flask", "HTML/CSS", "JavaScript"],
        },
    ],
    "education": [
        {
            "school": "Khon Kaen University",
            "degree": "Bachelor of Science – Statistics",   # TODO ตรวจสอบชื่อปริญญา
            "period": "Present",                              # TODO ใส่ปีที่เข้าเรียน เช่น 2023 – 2027
            "logo": "KKU",
            "detail": "Department of Statistics. Relevant courses: AI Prototype, Probability & Statistics, Data Analysis.",
        },
    ],
    "projects": [
        {
            "name": "My First Flask App",
            "period": "2026",
            "desc": "A first Flask web server with simple routes returning text and HTML, running on port 5002.",
            "tags": ["Python", "Flask"],
        },
        {
            "name": "Sirikorn CV – LinkedIn-style Profile Page",
            "period": "2026",
            "desc": "A personal CV web page rendered by Flask (Jinja template) with responsive CSS and interactive JavaScript.",
            "tags": ["Flask", "HTML", "CSS", "JavaScript"],
        },
    ],
    "skills": [
        {"name": "Statistics", "endorse": 0},
        {"name": "Python", "endorse": 0},
        {"name": "Data Analysis", "endorse": 0},
        {"name": "Flask", "endorse": 0},
        {"name": "HTML / CSS", "endorse": 0},
        {"name": "JavaScript", "endorse": 0},
        {"name": "Machine Learning", "endorse": 0},
        {"name": "R", "endorse": 0},
    ],
    "certifications": [
        # TODO เพิ่มใบรับรองจริง เช่น {"name": "...", "issuer": "...", "date": "..."}
    ],
    "languages": [
        {"name": "Thai", "level": "Native or bilingual proficiency"},
        {"name": "English", "level": "Professional working proficiency"},  # TODO
    ],
}


@app.route("/sirikornCV")
def sirikornCV():
    return render_template("sirikornCV.html", cv=CV_DATA)
#ตามอาจารย์ให้สร้าง route /receive_get เพื่อรับข้อมูลจาก GET request และแสดงผลใน console

@app.route('/receive_get', methods=['GET'])
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'

#add route /request เพื่อรับข้อมูลจาก POST request และแสดงผลใน console
@app.route('/request_post',methods=['POST']) 
def web_service_API():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json

    print(inmessage)
    
    
    json_data = json.dumps({'y': 'received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data



@app.route("/sirikornCV/api")          # ส่งข้อมูล CV เป็น JSON (ให้ JavaScript หรือโปรแกรมอื่นเรียกใช้ได้)
def sirikornCV_api():
    return jsonify(CV_DATA)


if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5002)#host='localhost' = run on internet ,port=5001

