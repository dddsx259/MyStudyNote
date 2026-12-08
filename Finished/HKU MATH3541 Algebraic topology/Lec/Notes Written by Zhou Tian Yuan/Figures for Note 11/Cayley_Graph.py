# Cayley Graph
from math import *
from manim import *
TESTING = False
class Integers(Scene):
    def construct(self):
        self.camera.background_color = WHITE
        if TESTING == True: # Global Coordinate System
            X_Axis = Arrow([-config.frame_width/2, 0, 0],
                           [ config.frame_width/2, 0, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            Y_Axis = Arrow([0, -config.frame_height/2, 0],
                           [0,  config.frame_height/2, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            X_Label = MathTex(r"x", color = BLACK, font_size = 20)
            Y_Label = MathTex(r"y", color = BLACK, font_size = 20)
            X_Label.to_corner(RIGHT)
            Y_Label.to_corner(UP)
            X_Label.shift([   0, -0.1, 0])
            Y_Label.shift([-0.1,    0, 0])
            self.add(X_Axis, Y_Axis, X_Label, Y_Label)
            for x in range(-7,8,1):
                if x != 0:
                    X_Isopleth = DashedLine([x, -config.frame_height/2, 0],
                                            [x,  config.frame_height/2, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    X_Intercept = Line([x, -0.1, 0], [x,  0.1, 0], stroke_width = 2, color = BLACK)
                    X_Intercept_Label = MathTex(str(x), color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([x-0.1, -0.1, 0])
                    self.add(X_Isopleth, X_Intercept, X_Intercept_Label)
                else:
                    X_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(X_Intercept_Label)
            for y in range(-4,5,1):
                if y != 0:
                    Y_Isopleth = DashedLine([-config.frame_width/2, y, 0],
                                            [ config.frame_width/2, y, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    Y_Intercept = Line([-0.1, y, 0], [ 0.1, y, 0], stroke_width = 2, color = BLACK)
                    Y_Intercept_Label = MathTex(str(y), color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1,y-0.1, 0])
                    self.add(Y_Isopleth, Y_Intercept, Y_Intercept_Label)
                else:
                    Y_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(Y_Intercept_Label)
        for x in range(-10,11,1):
            X1_Intercept = Dot([x,  2, 0], color = BLACK, radius = 0.05)
            X2_Intercept = Dot([x,  0, 0], color = BLACK, radius = 0.05)
            X3_Intercept = Dot([x, -2, 0], color = BLACK, radius = 0.05)
            X1_Intercept_Label = MathTex(str(x), color = BLACK, font_size = 20)
            X2_Intercept_Label = MathTex(str(x), color = BLACK, font_size = 20)
            X3_Intercept_Label = MathTex(str(x), color = BLACK, font_size = 20)
            X1_Intercept_Label.move_to([x,  1.7, 0])
            X2_Intercept_Label.move_to([x, -0.3, 0])
            X3_Intercept_Label.move_to([x, -2.3, 0])
            self.add(X1_Intercept, X1_Intercept_Label,
                     X2_Intercept, X2_Intercept_Label,
                     X3_Intercept, X3_Intercept_Label)
        for x in range(-10,11,1):
            A1_1 = Arrow([x,  2, 0], [x+1,  2,0], stroke_width = 1.5, color = RED, buff = 0, tip_length=0.1)
            A2_1 = Arrow([x,  0, 0], [x+1,  0,0], stroke_width = 1.5, color = RED, buff = 0, tip_length=0.1)
            A2_2 = CurvedArrow([x,  0, 0], [x+2,  0,0], radius = -2*sqrt(3)/3, stroke_width = 1.5, color = ORANGE, tip_length=0.1)
            A3_1 = Arrow([x, -2, 0], [x+1, -2,0], stroke_width = 1.5, color = RED, buff = 0, tip_length=0.1)
            A3_2 = CurvedArrow([x, -2, 0], [x+2, -2,0], radius = -2*sqrt(3)/3, stroke_width = 1.5, color = ORANGE, tip_length=0.1)
            A3_3 = CurvedArrow([x, -2, 0], [x+3, -2,0], radius = sqrt(3), stroke_width = 1.5, color = GREEN, tip_length=0.1)
            self.add(A1_1,
                     A2_1, A2_2,
                     A3_1, A3_2, A3_3)

class Integers_Modulo_12(Scene):
    def construct(self):
        self.camera.background_color = WHITE
        if TESTING == True: # Global Coordinate System
            X_Axis = Arrow([-config.frame_width/2, 0, 0],
                           [ config.frame_width/2, 0, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            Y_Axis = Arrow([0, -config.frame_height/2, 0],
                           [0,  config.frame_height/2, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            X_Label = MathTex(r"x", color = BLACK, font_size = 20)
            Y_Label = MathTex(r"y", color = BLACK, font_size = 20)
            X_Label.to_corner(RIGHT)
            Y_Label.to_corner(UP)
            X_Label.shift([   0, -0.1, 0])
            Y_Label.shift([-0.1,    0, 0])
            self.add(X_Axis, Y_Axis, X_Label, Y_Label)
            for x in range(-7,8,1):
                if x != 0:
                    X_Isopleth = DashedLine([x, -config.frame_height/2, 0],
                                            [x,  config.frame_height/2, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    X_Intercept = Line([x, -0.1, 0], [x,  0.1, 0], stroke_width = 2, color = BLACK)
                    X_Intercept_Label = MathTex(str(x), color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([x-0.1, -0.1, 0])
                    self.add(X_Isopleth, X_Intercept, X_Intercept_Label)
                else:
                    X_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(X_Intercept_Label)
            for y in range(-4,5,1):
                if y != 0:
                    Y_Isopleth = DashedLine([-config.frame_width/2, y, 0],
                                            [ config.frame_width/2, y, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    Y_Intercept = Line([-0.1, y, 0], [ 0.1, y, 0], stroke_width = 2, color = BLACK)
                    Y_Intercept_Label = MathTex(str(y), color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1,y-0.1, 0])
                    self.add(Y_Isopleth, Y_Intercept, Y_Intercept_Label)
                else:
                    Y_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(Y_Intercept_Label)
        for k in range(0,12,1):
            X_Intercept = Dot([3.5*cos(k*pi/6), 3.5*sin(k*pi/6), 0], color = BLACK, radius = 0.05)
            X_Intercept_Label = MathTex(str(k), color = BLACK, font_size = 20)
            X_Intercept_Label.move_to([3.8*cos(k*pi/6), 3.8*sin(k*pi/6), 0])
            self.add(X_Intercept, X_Intercept_Label)
        for k in range(0,12,1):
            A_1 = Arrow([    3.5*cos(k*pi/6),     3.5*sin(k*pi/6), 0],
                        [3.5*cos((k+1)*pi/6), 3.5*sin((k+1)*pi/6), 0],
                        stroke_width = 1.5,
                        buff = 0,
                        color = RED,
                        tip_length=0.1)
            A_2 = Arrow([    3.5*cos(k*pi/6),     3.5*sin(k*pi/6), 0],
                        [3.5*cos((k+3)*pi/6), 3.5*sin((k+3)*pi/6), 0],
                        stroke_width = 1.5,
                        buff = 0,
                        color = ORANGE,
                        tip_length=0.1)
            A_3 = Arrow([    3.5*cos(k*pi/6),     3.5*sin(k*pi/6), 0],
                        [3.5*cos((k+4)*pi/6), 3.5*sin((k+4)*pi/6), 0],
                        stroke_width = 1.5,
                        buff = 0,
                        color = GREEN,
                        tip_length=0.1)
            self.add(A_1,A_2,A_3)

class D8_and_Q8(Scene):
    def construct(self):
        self.camera.background_color = WHITE
        if TESTING == True: # Global Coordinate System
            X_Axis = Arrow([-config.frame_width/2, 0, 0],
                           [ config.frame_width/2, 0, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            Y_Axis = Arrow([0, -config.frame_height/2, 0],
                           [0,  config.frame_height/2, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            X_Label = MathTex(r"x", color = BLACK, font_size = 20)
            Y_Label = MathTex(r"y", color = BLACK, font_size = 20)
            X_Label.to_corner(RIGHT)
            Y_Label.to_corner(UP)
            X_Label.shift([   0, -0.1, 0])
            Y_Label.shift([-0.1,    0, 0])
            self.add(X_Axis, Y_Axis, X_Label, Y_Label)
            for x in range(-7,8,1):
                if x != 0:
                    X_Isopleth = DashedLine([x, -config.frame_height/2, 0],
                                            [x,  config.frame_height/2, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    X_Intercept = Line([x, -0.1, 0], [x,  0.1, 0], stroke_width = 2, color = BLACK)
                    X_Intercept_Label = MathTex(str(x), color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([x-0.1, -0.1, 0])
                    self.add(X_Isopleth, X_Intercept, X_Intercept_Label)
                else:
                    X_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(X_Intercept_Label)
            for y in range(-4,5,1):
                if y != 0:
                    Y_Isopleth = DashedLine([-config.frame_width/2, y, 0],
                                            [ config.frame_width/2, y, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    Y_Intercept = Line([-0.1, y, 0], [ 0.1, y, 0], stroke_width = 2, color = BLACK)
                    Y_Intercept_Label = MathTex(str(y), color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1,y-0.1, 0])
                    self.add(Y_Isopleth, Y_Intercept, Y_Intercept_Label)
                else:
                    Y_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(Y_Intercept_Label)
        
        X1_D8_Intercept = Dot([  -2, 0, 0], color = BLACK, radius = 0.05)
        X2_D8_Intercept = Dot([-0.5, 0, 0], color = BLACK, radius = 0.05)
        X1_Q8_Intercept = Dot([   5, 0, 0], color = BLACK, radius = 0.05)
        X2_Q8_Intercept = Dot([ 6.5, 0, 0], color = BLACK, radius = 0.05)
        X1_D8_Intercept_Label = MathTex(         r"z", color = BLACK, font_size = 20)
        X2_D8_Intercept_Label = MathTex(   r"\bar{z}", color = BLACK, font_size = 20)
        X1_Q8_Intercept_Label = MathTex(         r"1", color = BLACK, font_size = 20)
        X2_Q8_Intercept_Label = MathTex(r"\mathbf{k}", color = BLACK, font_size = 20)
        X1_D8_Intercept_Label.move_to([-2.3, 0, 0])
        X2_D8_Intercept_Label.move_to([-0.2, 0, 0])
        X1_Q8_Intercept_Label.move_to([ 4.7, 0, 0])
        X2_Q8_Intercept_Label.move_to([ 6.8, 0, 0])
        self.add(X1_D8_Intercept, X2_D8_Intercept, X1_Q8_Intercept, X2_Q8_Intercept,
                 X1_D8_Intercept_Label, X2_D8_Intercept_Label, X1_Q8_Intercept_Label, X2_Q8_Intercept_Label)
        A1_D4 = Arrow([  -2, 0, 0], [-3.5, 1.5, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_D4 = Arrow([-3.5, 3, 0], [-0.5,   0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A1_Q4 = Arrow([   5, 0, 0], [ 3.5, 1.5, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_Q4 = Arrow([ 3.5, 3, 0], [ 6.5,   0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A1_D4, A2_D4, A1_Q4, A2_Q4)

        X1_D8_Intercept = Dot([-3.5, 1.5, 0], color = BLACK, radius = 0.05)
        X2_D8_Intercept = Dot([-3.5,   3, 0], color = BLACK, radius = 0.05)
        X1_Q8_Intercept = Dot([ 3.5, 1.5, 0], color = BLACK, radius = 0.05)
        X2_Q8_Intercept = Dot([ 3.5,   3, 0], color = BLACK, radius = 0.05)
        X1_D8_Intercept_Label = MathTex(       r"\mathrm{i}z", color = BLACK, font_size = 20)
        X2_D8_Intercept_Label = MathTex(r"-\mathrm{i}\bar{z}", color = BLACK, font_size = 20)
        X1_Q8_Intercept_Label = MathTex(        r"\mathbf{i}", color = BLACK, font_size = 20)
        X2_Q8_Intercept_Label = MathTex(       r"-\mathbf{j}", color = BLACK, font_size = 20)
        X1_D8_Intercept_Label.move_to([-3.5, 1.2, 0])
        X2_D8_Intercept_Label.move_to([-3.5, 3.3, 0])
        X1_Q8_Intercept_Label.move_to([ 3.5, 1.2, 0])
        X2_Q8_Intercept_Label.move_to([ 3.5, 3.3, 0])
        self.add(X1_D8_Intercept, X2_D8_Intercept, X1_Q8_Intercept, X2_Q8_Intercept,
                 X1_D8_Intercept_Label, X2_D8_Intercept_Label, X1_Q8_Intercept_Label, X2_Q8_Intercept_Label)
        A1_D4 = Arrow([-3.5, 1.5, 0], [  -5, 0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_D4 = Arrow([-6.5,   0, 0], [-3.5, 3, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A1_Q4 = Arrow([ 3.5, 1.5, 0], [   2, 0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_Q4 = Arrow([ 0.5,   0, 0], [ 3.5, 3, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A1_D4, A2_D4, A1_Q4, A2_Q4)

        X1_D8_Intercept = Dot([  -5, 0, 0], color = BLACK, radius = 0.05)
        X2_D8_Intercept = Dot([-6.5, 0, 0], color = BLACK, radius = 0.05)
        X1_Q8_Intercept = Dot([   2, 0, 0], color = BLACK, radius = 0.05)
        X2_Q8_Intercept = Dot([ 0.5, 0, 0], color = BLACK, radius = 0.05)
        X1_D8_Intercept_Label = MathTex(         r"-z", color = BLACK, font_size = 20)
        X2_D8_Intercept_Label = MathTex(   r"-\bar{z}", color = BLACK, font_size = 20)
        X1_Q8_Intercept_Label = MathTex(         r"-1", color = BLACK, font_size = 20)
        X2_Q8_Intercept_Label = MathTex(r"-\mathbf{k}", color = BLACK, font_size = 20)
        X1_D8_Intercept_Label.move_to([-4.7, 0, 0])
        X2_D8_Intercept_Label.move_to([-6.8, 0, 0])
        X1_Q8_Intercept_Label.move_to([ 2.3, 0, 0])
        X2_Q8_Intercept_Label.move_to([ 0.2, 0, 0])
        self.add(X1_D8_Intercept, X2_D8_Intercept, X1_Q8_Intercept, X2_Q8_Intercept,
                 X1_D8_Intercept_Label, X2_D8_Intercept_Label, X1_Q8_Intercept_Label, X2_Q8_Intercept_Label)
        A1_D4 = Arrow([  -5,  0, 0], [-3.5, -1.5, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_D4 = Arrow([-3.5, -3, 0], [-6.5,    0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A1_Q4 = Arrow([   2,  0, 0], [ 3.5, -1.5, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_Q4 = Arrow([ 3.5, -3, 0], [ 0.5,    0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A1_D4, A2_D4, A1_Q4, A2_Q4)

        X1_D8_Intercept = Dot([-3.5, -1.5, 0], color = BLACK, radius = 0.05)
        X2_D8_Intercept = Dot([-3.5,   -3, 0], color = BLACK, radius = 0.05)
        X1_Q8_Intercept = Dot([ 3.5, -1.5, 0], color = BLACK, radius = 0.05)
        X2_Q8_Intercept = Dot([ 3.5,   -3, 0], color = BLACK, radius = 0.05)
        X1_D8_Intercept_Label = MathTex(     r"-\mathrm{i}z", color = BLACK, font_size = 20)
        X2_D8_Intercept_Label = MathTex(r"\mathrm{i}\bar{z}", color = BLACK, font_size = 20)
        X1_Q8_Intercept_Label = MathTex(      r"-\mathbf{i}", color = BLACK, font_size = 20)
        X2_Q8_Intercept_Label = MathTex(       r"\mathbf{j}", color = BLACK, font_size = 20)
        X1_D8_Intercept_Label.move_to([-3.5, -1.2, 0])
        X2_D8_Intercept_Label.move_to([-3.5, -3.3, 0])
        X1_Q8_Intercept_Label.move_to([ 3.5, -1.2, 0])
        X2_Q8_Intercept_Label.move_to([ 3.5, -3.3, 0])
        self.add(X1_D8_Intercept, X2_D8_Intercept, X1_Q8_Intercept, X2_Q8_Intercept,
                 X1_D8_Intercept_Label, X2_D8_Intercept_Label, X1_Q8_Intercept_Label, X2_Q8_Intercept_Label)
        A1_D4 = Arrow([-3.5, -1.5, 0], [  -2,  0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_D4 = Arrow([-0.5,    0, 0], [-3.5, -3, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A1_Q4 = Arrow([ 3.5, -1.5, 0], [   5,  0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        A2_Q4 = Arrow([ 6.5,    0, 0], [ 3.5, -3, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A1_D4, A2_D4, A1_Q4, A2_Q4)

        self.add(DoubleArrow([  -2,    0, 0], [-0.5,  0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(DoubleArrow([-3.5,  1.5, 0], [-3.5,  3, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(DoubleArrow([  -5,    0, 0], [-6.5,  0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(DoubleArrow([-3.5, -1.5, 0], [-3.5, -3, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        
        self.add(Arrow([   5,    0, 0], [ 3.5,   -3, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(Arrow([ 6.5,    0, 0], [ 3.5, -1.5, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(Arrow([ 3.5,   -3, 0], [   2,    0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(Arrow([ 3.5, -1.5, 0], [ 0.5,    0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(Arrow([   2,    0, 0], [ 3.5,    3, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(Arrow([ 0.5,    0, 0], [ 3.5,  1.5, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(Arrow([ 3.5,    3, 0], [   5,    0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))
        self.add(Arrow([ 3.5,  1.5, 0], [ 6.5,    0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1))

class F2(Scene):
    def construct(self):
        self.camera.background_color = WHITE
        if TESTING == True: # Global Coordinate System
            X_Axis = Arrow([-config.frame_width/2, 0, 0],
                           [ config.frame_width/2, 0, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            Y_Axis = Arrow([0, -config.frame_height/2, 0],
                           [0,  config.frame_height/2, 0],
                           stroke_width = 3,
                           color = BLACK,
                           buff = 0,
                           tip_length=0.2)
            X_Label = MathTex(r"x", color = BLACK, font_size = 20)
            Y_Label = MathTex(r"y", color = BLACK, font_size = 20)
            X_Label.to_corner(RIGHT)
            Y_Label.to_corner(UP)
            X_Label.shift([   0, -0.1, 0])
            Y_Label.shift([-0.1,    0, 0])
            self.add(X_Axis, Y_Axis, X_Label, Y_Label)
            for x in range(-7,8,1):
                if x != 0:
                    X_Isopleth = DashedLine([x, -config.frame_height/2, 0],
                                            [x,  config.frame_height/2, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    X_Intercept = Line([x, -0.1, 0], [x,  0.1, 0], stroke_width = 2, color = BLACK)
                    X_Intercept_Label = MathTex(str(x), color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([x-0.1, -0.1, 0])
                    self.add(X_Isopleth, X_Intercept, X_Intercept_Label)
                else:
                    X_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    X_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(X_Intercept_Label)
            for y in range(-4,5,1):
                if y != 0:
                    Y_Isopleth = DashedLine([-config.frame_width/2, y, 0],
                                            [ config.frame_width/2, y, 0],
                                            stroke_width = 1.5,
                                            color = BLUE)
                    Y_Intercept = Line([-0.1, y, 0], [ 0.1, y, 0], stroke_width = 2, color = BLACK)
                    Y_Intercept_Label = MathTex(str(y), color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1,y-0.1, 0])
                    self.add(Y_Isopleth, Y_Intercept, Y_Intercept_Label)
                else:
                    Y_Intercept_Label = MathTex(  r"O", color = BLACK, font_size = 20)
                    Y_Intercept_Label.move_to([ -0.1, -0.1, 0])
                    self.add(Y_Intercept_Label)

        X_Intercept = Dot([0, 0, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"e", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-0.3, -0.3, 0])
        self.add(X_Intercept,X_Intercept_Label)


        X_Intercept = Dot([2, 0, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"a", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([1.7, -0.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([0, 0, 0], [2, 0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([-2, 0, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{a}", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-2.3, -0.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([-2, 0, 0], [0, 0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)
        
        X_Intercept = Dot([0, 2, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"b", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-0.3, 1.7, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([0, 0, 0], [0, 2, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([0, -2, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{b}", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-0.3, -2.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([0, -2, 0], [0, 0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)


        X_Intercept = Dot([3, 0, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"a^2", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([2.7, -0.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([2, 0, 0], [3, 0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)
        
        X_Intercept = Dot([2, 1, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"ab", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([1.7, 0.7, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([2, 0, 0], [2, 1, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([2, -1, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"a\bar{b}", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([1.7, -1.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([2, 0, 0], [2, -1, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([-3, 0, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{a}^2", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-3.3, -0.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([-3, 0, 0], [-2, 0, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)
        
        X_Intercept = Dot([-2, 1, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{a}b", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-2.3, 0.7, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([-2, 0, 0], [-2, 1, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([-2, -1, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{a}\bar{b}", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-2.3, -1.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([-2, -1, 0], [-2, 0, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([1, 2, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"ba", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([0.7, 1.7, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([0, 2, 0], [1, 2, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([-1, 2, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"b\bar{a}", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-1.3, 1.7, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([-1, 2, 0], [0, 2, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)
        
        X_Intercept = Dot([0, 3, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"b^2", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-0.3, 2.7, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([0, 2, 0], [0, 3, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([1, -2, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{b}a", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([0.7, -2.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([0, -2, 0], [1, -2, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([-1, -2, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{b}\bar{a}", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-1.3, -2.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([-1, -2, 0], [0, -2, 0], stroke_width = 1.5, buff = 0, color = RED, tip_length=0.1)
        self.add(A)

        X_Intercept = Dot([0, -3, 0], color = BLACK, radius = 0.05)
        X_Intercept_Label = MathTex(r"\bar{b}^2", color = BLACK, font_size = 20)
        X_Intercept_Label.move_to([-0.3, -3.3, 0])
        self.add(X_Intercept,X_Intercept_Label)
        A = Arrow([0, -3, 0], [0, -2, 0], stroke_width = 1.5, buff = 0, color = BLUE, tip_length=0.1)
        self.add(A)

        # Length 3 words from a^2 (3,0,0)
        # a^3
        X_Intercept = Dot([3.5, 0, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"a^3", color=BLACK, font_size=20).move_to([3.2, -0.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([3,0,0], [3.5,0,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # a^2b
        X_Intercept = Dot([3, 0.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"a^2b", color=BLACK, font_size=20).move_to([2.7, 0.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([3,0,0], [3,0.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # a^2\bar{b}
        X_Intercept = Dot([3, -0.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"a^2\bar{b}", color=BLACK, font_size=20).move_to([2.7, -0.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([3,0,0], [3,-0.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from ab (2,1,0)
        # aba
        X_Intercept = Dot([2.5, 1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"aba", color=BLACK, font_size=20).move_to([2.2, 0.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([2,1,0], [2.5,1,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # ab\bar{a}
        X_Intercept = Dot([1.5, 1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"ab\bar{a}", color=BLACK, font_size=20).move_to([1.2, 0.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1.5,1,0], [2,1,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # ab^2
        X_Intercept = Dot([2, 1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"ab^2", color=BLACK, font_size=20).move_to([1.7, 1.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([2,1,0], [2,1.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from a\bar{b} (2,-1,0)

        # a\bar{b}a
        X_Intercept = Dot([2.5, -1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"a\bar{b}a", color=BLACK, font_size=20).move_to([2.2, -1.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([2,-1,0], [2.5,-1,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # a\bar{b}\bar{a}
        X_Intercept = Dot([1.5, -1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"a\bar{b}\bar{a}", color=BLACK, font_size=20).move_to([1.2, -1.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1.5,-1,0], [2,-1,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # a\bar{b}^2
        X_Intercept = Dot([2, -1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"a\bar{b}^2", color=BLACK, font_size=20).move_to([1.7, -1.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([2,-1,0], [2,-1.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from \bar{a}^2 (-3,0,0)
        # \bar{a}^3
        X_Intercept = Dot([-3.5, 0, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}^3", color=BLACK, font_size=20).move_to([-3.8, -0.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-3.5,0,0], [-3,0,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{a}^2b
        X_Intercept = Dot([-3, 0.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}^2b", color=BLACK, font_size=20).move_to([-3.3, 0.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-3,0,0], [-3,0.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # \bar{a}^2\bar{b}
        X_Intercept = Dot([-3, -0.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}^2\bar{b}", color=BLACK, font_size=20).move_to([-3.3, -0.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-3,-0.5,0], [-3,0,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from \bar{a}b (-2,1,0)
        # \bar{a}ba
        X_Intercept = Dot([-1.5, 1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}ba", color=BLACK, font_size=20).move_to([-1.8, 0.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-2,1,0], [-1.5,1,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{a}b\bar{a}
        X_Intercept = Dot([-2.5, 1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}b\bar{a}", color=BLACK, font_size=20).move_to([-2.8, 0.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-2.5, 1, 0], [-2, 1, 0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{a}b^2
        X_Intercept = Dot([-2, 1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}b^2", color=BLACK, font_size=20).move_to([-2.3, 1.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-2,1,0], [-2,1.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from \bar{a}\bar{b} (-2,-1,0)
        # \bar{a}\bar{b}a
        X_Intercept = Dot([-1.5, -1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}\bar{b}a", color=BLACK, font_size=20).move_to([-1.8, -1.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-2,-1,0], [-1.5,-1,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{a}\bar{b}\bar{a}
        X_Intercept = Dot([-2.5, -1, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}\bar{b}\bar{a}", color=BLACK, font_size=20).move_to([-2.8, -1.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-2.5,-1,0], [-2,-1,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{a}\bar{b}^2
        X_Intercept = Dot([-2, -1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{a}\bar{b}^2", color=BLACK, font_size=20).move_to([-2.3, -1.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-2,-1.5,0], [-2,-1,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))





        # Now start the correction
                # Now start the correction
        # Length 3 words from ba (1,2,0)
        # ba^2
        X_Intercept = Dot([1.5, 2, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"ba^2", color=BLACK, font_size=20).move_to([1.2, 1.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1,2,0], [1.5,2,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # bab
        X_Intercept = Dot([1, 2.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"bab", color=BLACK, font_size=20).move_to([0.7, 2.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1,2,0], [1,2.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # ba\bar{b}
        X_Intercept = Dot([1, 1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"ba\bar{b}", color=BLACK, font_size=20).move_to([0.7, 1.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1,1.5,0], [1,2,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from b\bar{a} (-1,2,0)
        # b\bar{a}b
        X_Intercept = Dot([-1, 2.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"b\bar{a}b", color=BLACK, font_size=20).move_to([-1.3, 2.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-1,2,0], [-1,2.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # b\bar{a}\bar{b}
        X_Intercept = Dot([-1, 1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"b\bar{a}\bar{b}", color=BLACK, font_size=20).move_to([-1.3, 1.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-1,1.5,0], [-1,2,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # b\bar{a}^2
        X_Intercept = Dot([-1.5, 2, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"b\bar{a}^2", color=BLACK, font_size=20).move_to([-1.8, 1.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-1.5,2,0], [-1,2,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # Length 3 words from b^2 (0,3,0)
        # b^2a
        X_Intercept = Dot([0.5, 3, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"b^2a", color=BLACK, font_size=20).move_to([0.2, 2.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([0,3,0], [0.5,3,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # b^2\bar{a}
        X_Intercept = Dot([-0.5, 3, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"b^2\bar{a}", color=BLACK, font_size=20).move_to([-0.8, 2.7, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-0.5,3,0], [0,3,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # b^3
        X_Intercept = Dot([0, 3.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"b^3", color=BLACK, font_size=20).move_to([-0.3, 3.2, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([0,3,0], [0,3.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from \bar{b}a (1,-2,0)
        # \bar{b}a^2
        X_Intercept = Dot([1.5, -2, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}a^2", color=BLACK, font_size=20).move_to([1.2, -2.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1,-2,0], [1.5,-2,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{b}ab
        X_Intercept = Dot([1, -1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}ab", color=BLACK, font_size=20).move_to([0.7, -1.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1,-2,0], [1,-1.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # \bar{b}a\bar{b}
        X_Intercept = Dot([1, -2.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}a\bar{b}", color=BLACK, font_size=20).move_to([0.7, -2.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([1,-2.5,0], [1,-2,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from \bar{b}\bar{a} (-1,-2,0)
        # \bar{b}\bar{a}b
        X_Intercept = Dot([-1, -1.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}\bar{a}b", color=BLACK, font_size=20).move_to([-1.3, -1.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-1,-2,0], [-1,-1.5,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # \bar{b}\bar{a}^2
        X_Intercept = Dot([-1.5, -2, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}\bar{a}^2", color=BLACK, font_size=20).move_to([-1.8, -2.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-1.5,-2,0], [-1,-2,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{b}\bar{a}\bar{b}
        X_Intercept = Dot([-1, -2.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}\bar{a}\bar{b}", color=BLACK, font_size=20).move_to([-1.3, -2.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-1,-2.5,0], [-1,-2,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))

        # Length 3 words from \bar{b}^2 (0,-3,0)
        # \bar{b}^2a
        X_Intercept = Dot([0.5, -3, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}^2a", color=BLACK, font_size=20).move_to([0.2, -3.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([0,-3,0], [0.5,-3,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{b}^2\bar{a}
        X_Intercept = Dot([-0.5, -3, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}^2\bar{a}", color=BLACK, font_size=20).move_to([-0.8, -3.3, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([-0.5,-3,0], [0,-3,0], stroke_width=1.5, buff=0, color=RED, tip_length=0.1))

        # \bar{b}^3
        X_Intercept = Dot([0, -3.5, 0], color=BLACK, radius=0.05)
        X_Intercept_Label = MathTex(r"\bar{b}^3", color=BLACK, font_size=20).move_to([-0.3, -3.8, 0])
        self.add(X_Intercept, X_Intercept_Label)
        self.add(Arrow([0,-3.5,0], [0,-3,0], stroke_width=1.5, buff=0, color=BLUE, tip_length=0.1))
