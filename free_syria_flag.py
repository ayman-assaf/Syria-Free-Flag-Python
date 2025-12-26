import turtle


def draw_star(t, x, y, size, color):
    """دالة مخصصة لرسم نجمة خماسية بدقة"""
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()


def draw_syrian_project():
    # إعداد الشاشة
    screen = turtle.Screen()
    screen.setup(width=900, height=700)
    screen.title("مشروع سوريا حرة - برمجة خاصة")
    screen.bgcolor("#f0f0f0")  # خلفية هادئة لإبراز العلم

    t = turtle.Turtle()
    t.speed(0)  # أسرع سرعة رسم
    t.hideturtle()

    # أبعاد العلم
    width = 600
    height = 400
    start_x = -300
    start_y = 150

    # 1. رسم المستطيل الأخضر (العلوي)
    t.penup()
    t.goto(start_x, start_y)
    t.pendown()
    t.fillcolor("#007A3D")  # الأخضر السوري الصحيح
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height / 3)
        t.right(90)
    t.end_fill()

    # 2. رسم المستطيل الأبيض (الأوسط)
    t.penup()
    t.goto(start_x, start_y - (height / 3))
    t.pendown()
    t.fillcolor("#FFFFFF")
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height / 3)
        t.right(90)
    t.end_fill()

    # 3. رسم المستطيل الأسود (السفلي)
    t.penup()
    t.goto(start_x, start_y - (2 * height / 3))
    t.pendown()
    t.fillcolor("#000000")
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height / 3)
        t.right(90)
    t.end_fill()

    # 4. رسم الثلاث نجمات الحمراء (بحجم أكبر وتوزيع دقيق)
    star_size = 70  # تكبير حجم النجوم كما طلبت
    star_y = start_y - (height / 2) + 15  # وضعها في منتصف الشريط الأبيض

    # النجمة الأولى (يسار)
    draw_star(t, -180, star_y, star_size, "#EE2737")

    # النجمة الثانية (وسط)
    draw_star(t, -35, star_y, star_size, "#EE2737")

    # النجمة الثالثة (يمين)
    draw_star(t, 110, star_y, star_size, "#EE2737")

    # 5. كتابة النصوص المرافقة للمشروع
    t.penup()

    # النص العلوي الأول
    t.goto(0, 240)
    t.pencolor("blue")
    t.write("جَاءَنَا المَدَدُ مِنَ اللهِ الوَاحِدِ الأَحَدِ", align="center", font=("Arial", 22, "bold"))

    # النص العلوي الثاني
    t.goto(0, 200)
    t.pencolor("red")
    t.write("سقط هبل سقط هبل", align="center", font=("Arial", 20, "bold"))

    # النص السفلي
    t.goto(0, -320)
    t.pencolor("#007A3D")
    t.write("دِمَشْقُ لَنَا إِلَى يَوْمِ القِيَامَةِ", align="center", font=("Arial", 22, "bold"))

    # إبقاء النافذة مفتوحة
    screen.mainloop()


if __name__ == "__main__":
    draw_syrian_project()