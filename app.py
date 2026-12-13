from flask import Flask , render_template_string,request
app = Flask(__name__)
shop_name=("لمسه_فن")
product_1="تابلوه"
sizes=["15x21", "20x30", "30x40", "40x50", "60x90"]
prices=[35,60,150,250,500]
prices_protect=[35,60,150,300,600]
@app.route("/",methods=["GET" , "POST"])
def home():
    name=request.form.get("name")
    if request.method =="POST":
        return "اهلا بيكى يا " + name
    return render_template_string("""
<h2>اهلا بيكى في لمسه فن</h2>
<form method="post">
    <label>؟اسمك ايه </label>
    <input type="text"
name="name" required>
    <button
type="submit">ارسال</button>
</form>
""")
name =input("اسمك ايه")
print("اهلا بيكي يا", name)
ask = input("عايزه تستفسري ولا تطلبي؟ للاستفسار 1 ، للطلب 2: ")
if ask =="1":
    print("دي كل المقاسات والاسعار:")
    print("15x21 - 35 - 35")
    print("20x30 - 60 - 60")
    print("30x40 - 150 - 150")
    print("40x50 - 250 - 300")
    print("60x90 - 500 - 600")
    print("اول سعر من غير حمايه ، تاني سعر بحمايه")
    go = input("لو عاوزه تطلبي دوسي 1 ، لو لا دوسي 2: ")
    if go =="2":
        print("تمام ، شكرا ليكي")
        exit()
while True:
    choise = input("اختاري المقاس :")
    print("اخترتي", choise)
    protect= input("عاوزه حمايه؟ للايوه 1 ، لولا 2")
    print("تمام حمايه" , protect)
    if protect =="1":
        print("السعر بالحمايه ")
    else:
        print("السعر من غير حمايه")
    if choise =="15x21":
        if protect =="1":
            print("السعر 35")
        else:
            print("السعر 35")
    elif choise =="20x30":
        if protect =="1":
            print("السعر 60")
        else:
            print("السعر 60")
    elif choise =="30x40":
        if protect =="1":
            print("السعر 150")
        else:
            print("السعر 150")
    elif choise =="40x50":
        if protect =="1":
            print("السعر 300")
        else:
            print("السعر 250")
    elif choise =="60x90":
        if protect =="1":
            print("السعر 600")
        else:
            print("السعر 500")
    print("تحب تحجز التابلوه ده؟ اكتب 1 لو ايوه ، اكتب 2 لو لا")
    book = input("اكتب 1 او 2")
    if book =="1":
        name = input("اسمك ايه")
        phone = input("رقم تليفونك")
        adress = input("عنوانك")
        import urllib.parse
        import os
        msg = "طلب جديد: " + name + ' التليفون: ' + phone + ' المقاس: ' + choise + ' العنوان: ' + adress
        link = "https://wa.me/201500419465?text=" + urllib.parse.quote(msg)
        print("تم الحجز")
        print("عشان تبعت الطلب لصاحب المحل دوس على اللينك ده:")
        print(link)
    again =input("عاوزه تطلبي حاجه تاني؟ لو ايوه دوسي 1 ، لو لا دوسي 2: ")
    if again =="2":
        print("تمام شكرا ليكي")
        break
    else:
        print("تمام ، شكرا ليكي")
if __name__ == "__main__":
  import os
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))  
    
