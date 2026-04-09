import turtle
class Figure:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.visible = False
    def setPosition(self, x, y):
        self.x = x
        self.y = y
    def show(self):
        self.visible = True
        self.draw("black")
    def hide(self):
        turtle.clear()
        self.visible = False
    def draw(self, color):
        pass
class X(Figure):
    def draw(self, color):
        turtle.penup()
        turtle.goto(self.x - 20, self.y - 20)
        turtle.pendown()
        turtle.color(color)
        turtle.goto(self.x + 20, self.y + 20)
        turtle.penup()
        turtle.goto(self.x - 20, self.y + 20)
        turtle.pendown()
        turtle.goto(self.x + 20, self.y - 20)
class O(Figure):
    def draw(self, color):
        turtle.penup()
        turtle.goto(self.x, self.y - 20)
        turtle.pendown()
        turtle.color(color)
        turtle.circle(20)
class Field(Figure):
    def draw(self, color):
        turtle.color(color)
        for x in [-50, 50]:
            turtle.penup()
            turtle.goto(x, -150)
            turtle.pendown()
            turtle.goto(x, 150)
        for y in [-50, 50]:
            turtle.penup()
            turtle.goto(-150, y)
            turtle.pendown()
            turtle.goto(150, y)
board = [[None]*3 for _ in range(3)]
current = "X"
def click(x, y):
    global current
    col = int((x + 150) // 100)
    row = int((y + 150) // 100)
    if 0 <= row < 3 and 0 <= col < 3 and board[row][col] is None:
        px = -100 + col * 100
        py = -100 + row * 100
        if current == "X":
            fig = X()
            current = "O"
        else:
            fig = O()
            current = "X"
        fig.setPosition(px, py)
        fig.show()
        board[row][col] = fig
turtle.speed(0)
field = Field()
field.setPosition(0, 0)
field.show()
turtle.listen()
turtle.onscreenclick(click)
turtle.done()