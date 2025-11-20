#  Modules  المكاتب
# اسم الملف: draw_kenzago.py
# شغله ببايثون (يفضل 3.x) وراح يفتح نافذة turtle ويرسم الاسم KEnzago
import turtle
import time

NAME = "Hacked Sorry"
FONT = ("Arial", 64, "bold")   # حجم ونوع الخط — عدله لو حبيت
SPACING = 65                   # المسافة الأفقية بين الحروف
START_X = - (len(NAME)-1) * SPACING / 2  # نبدأ من المنتصف تقريبًا

colors = ["#8B0000", "#8B0000", "#8B0000", "#8B0000", "#8B0000", "#8B0000", "#8B0000"]

screen = turtle.Screen()
screen.title("Drawing: " + NAME)
screen.bgcolor("black")

t = turtle.Turtle()
t.hideturtle()
t.penup()
t.speed(0)
t.goto(START_X, 0)

# لرسم كل حرف بشكل "كتابة" (تقدر تغيّر إلى رسم هندسي إذا حبيت)
for i, ch in enumerate(NAME):
    color = colors[i % len(colors)]
    t.color(color)
    t.goto(START_X + i * SPACING, 0)
    t.write(ch, font=FONT, align="center")
    # تأثير بسيط: يظهر الحرف ثم يتوهّج (تكبير/تصغير مؤقت)
    # سنحاكي التوهّج بتحريك القلم سريعًا للأمام/خلف ثم إرجاعه
    t.goto(t.xcor(), t.ycor() - 2)
    t.goto(t.xcor(), t.ycor() + 2)
    screen.update()
    time.sleep(0.25)

# نهاية: إظهار رسالة وخروج عند النقر
t.goto(0, -100)
t.color("white")
t.write("Press To Exit The Screen", font=("Arial", 18, "normal"), align="center")

screen.exitonclick()
