# Plane Models
from math import *
from manim import *
TESTING = False
class Torus(Scene):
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
        S    = Polygon([-0.5,    3, 0], [-6.5,    3, 0], [-6.5,   -3, 0], [-0.5,   -3, 0]).set_fill(ORANGE,0.2).set_stroke(width = 0)
        S_label = MathTex(r"S", font_size = 40, color = ORANGE).move_to([-3.5, 0, 0])
        Q1_1 = Polygon([ 0.5,  0.5, 0], [   4,  0.5, 0], [   4,   -3, 0], [ 0.5,   -3, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1_2 = Polygon([ 0.5,    3, 0], [   4,    3, 0], [   4,  2.5, 0], [ 0.5,  2.5, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1_3 = Polygon([   6,  0.5, 0], [ 6.5,  0.5, 0], [ 6.5,   -3, 0], [   6,   -3, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1_4 = Polygon([   6,    3, 0], [ 6.5,    3, 0], [ 6.5,  2.5, 0], [   6,  2.5, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1   = Union(Q1_1, Q1_2, Q1_3, Q1_4).set_fill(GREEN,0.2).set_stroke(width = 0)
        Q1_label = MathTex(r"Q_1", font_size = 40, color = GREEN).move_to([2, -1.5, 0])
        Q2_1 = Polygon([ 0.5,    3, 0], [ 6.5,    3, 0], [ 6.5,   -3, 0], [ 0.5,   -3, 0]).set_fill(PURPLE,0.2).set_stroke(width = 0)
        Q2_2 = Polygon([   1, -0.5, 0], [   3, -0.5, 0], [   3, -2.5, 0], [   1, -2.5, 0]).set_fill(PURPLE,0.2).set_stroke(width = 0)
        Q2   = Exclusion(Q2_1, Q2_2).set_fill(PURPLE,0.2).set_stroke(width = 0)
        Q2_label = MathTex(r"Q_2", font_size = 40, color = PURPLE).move_to([5, 1.5, 0])
        A1_1 = Arrow([-6.5,  3, 0], [-0.5,  3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_2 = Arrow([-6.5, -3, 0], [-0.5, -3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_3 = Arrow([-6.5, -3, 0], [-6.5,  3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_4 = Arrow([-0.5, -3, 0], [-0.5,  3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_1 = Arrow([ 0.5,  3, 0], [ 6.5,  3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_2 = Arrow([ 0.5, -3, 0], [ 6.5, -3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_3 = Arrow([ 0.5, -3, 0], [ 0.5,  3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_4 = Arrow([ 6.5, -3, 0], [ 6.5,  3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_1_label = MathTex(r"a", font_size = 40, color =  RED).move_to([-3.5,  3.3, 0])
        A1_2_label = MathTex(r"a", font_size = 40, color =  RED).move_to([-3.5, -3.3, 0])
        A1_3_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([-6.8,    0, 0])
        A1_4_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([-0.2,    0, 0])
        A2_1_label = MathTex(r"a", font_size = 40, color =  RED).move_to([ 3.5,  3.3, 0])
        A2_2_label = MathTex(r"a", font_size = 40, color =  RED).move_to([ 3.5, -3.3, 0])
        A2_3_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([ 6.8,    0, 0])
        A2_4_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([ 0.2,    0, 0])
        s0_1 = Dot([-6.5,  3, 0], color = BLACK, radius = 0.05)
        s0_2 = Dot([-0.5,  3, 0], color = BLACK, radius = 0.05)
        s0_3 = Dot([-6.5, -3, 0], color = BLACK, radius = 0.05)
        s0_4 = Dot([-0.5, -3, 0], color = BLACK, radius = 0.05)
        s0_5 = Dot([ 6.5,  3, 0], color = BLACK, radius = 0.05)
        s0_6 = Dot([ 0.5,  3, 0], color = BLACK, radius = 0.05)
        s0_7 = Dot([ 6.5, -3, 0], color = BLACK, radius = 0.05)
        s0_8 = Dot([ 0.5, -3, 0], color = BLACK, radius = 0.05)
        s0_1_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-6.8,  3.3, 0])
        s0_2_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-0.2,  3.3, 0])
        s0_3_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-6.8, -3.3, 0])
        s0_4_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-0.2, -3.3, 0])
        s0_5_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 6.8,  3.3, 0])
        s0_6_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 0.2,  3.3, 0])
        s0_7_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 6.8, -3.3, 0])
        s0_8_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 0.2, -3.3, 0])
        self.add(S,S_label,
                 Q1,Q2,Q1_label,Q2_label,
                 A1_1,A1_2,A1_3,A1_4,A2_1,A2_2,A2_3,A2_4,
                 A1_1_label,A1_2_label,A1_3_label,A1_4_label,
                 A2_1_label,A2_2_label,A2_3_label,A2_4_label,
                 s0_1,s0_2,s0_3,s0_4,s0_5,s0_6,s0_7,s0_8,
                 s0_1_label,s0_2_label,s0_3_label,s0_4_label,
                 s0_5_label,s0_6_label,s0_7_label,s0_8_label)

class Klein_Bottle(Scene):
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
        S    = Polygon([-0.5,    3, 0], [-6.5,    3, 0], [-6.5,   -3, 0], [-0.5,   -3, 0]).set_fill(ORANGE,0.2).set_stroke(width = 0)
        S_label = MathTex(r"S", font_size = 40, color = ORANGE).move_to([-3.5, 0, 0])
        Q1_1 = Polygon([ 0.5,  0.5, 0], [   4,  0.5, 0], [   4,   -3, 0], [ 0.5,   -3, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1_2 = Polygon([ 0.5,    3, 0], [   4,    3, 0], [   4,  2.5, 0], [ 0.5,  2.5, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1_3 = Polygon([   6,  0.5, 0], [ 6.5,  0.5, 0], [ 6.5,   -3, 0], [   6,   -3, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1_4 = Polygon([   6,    3, 0], [ 6.5,    3, 0], [ 6.5,  2.5, 0], [   6,  2.5, 0]).set_fill( GREEN,0.2).set_stroke(width = 0)
        Q1   = Union(Q1_1, Q1_2, Q1_3, Q1_4).set_fill(GREEN,0.2).set_stroke(width = 0)
        Q1_label = MathTex(r"Q_1", font_size = 40, color = GREEN).move_to([2, -1.5, 0])
        Q2_1 = Polygon([ 0.5,    3, 0], [ 6.5,    3, 0], [ 6.5,   -3, 0], [ 0.5,   -3, 0]).set_fill(PURPLE,0.2).set_stroke(width = 0)
        Q2_2 = Polygon([   1, -0.5, 0], [   3, -0.5, 0], [   3, -2.5, 0], [   1, -2.5, 0]).set_fill(PURPLE,0.2).set_stroke(width = 0)
        Q2   = Exclusion(Q2_1, Q2_2).set_fill(PURPLE,0.2).set_stroke(width = 0)
        Q2_label = MathTex(r"Q_2", font_size = 40, color = PURPLE).move_to([5, 1.5, 0])
        A1_1 = Arrow([-6.5,  3, 0], [-0.5,  3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_2 = Arrow([-6.5, -3, 0], [-0.5, -3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_3 = Arrow([-6.5,  3, 0], [-6.5, -3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_4 = Arrow([-0.5, -3, 0], [-0.5,  3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_1 = Arrow([ 0.5,  3, 0], [ 6.5,  3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_2 = Arrow([ 0.5, -3, 0], [ 6.5, -3, 0], color =  RED, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_3 = Arrow([ 0.5,  3, 0], [ 0.5, -3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A2_4 = Arrow([ 6.5, -3, 0], [ 6.5,  3, 0], color = BLUE, buff = 0, tip_length = 0.3, stroke_width = 2.5)
        A1_1_label = MathTex(r"a", font_size = 40, color =  RED).move_to([-3.5,  3.3, 0])
        A1_2_label = MathTex(r"a", font_size = 40, color =  RED).move_to([-3.5, -3.3, 0])
        A1_3_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([-6.8,    0, 0])
        A1_4_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([-0.2,    0, 0])
        A2_1_label = MathTex(r"a", font_size = 40, color =  RED).move_to([ 3.5,  3.3, 0])
        A2_2_label = MathTex(r"a", font_size = 40, color =  RED).move_to([ 3.5, -3.3, 0])
        A2_3_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([ 6.8,    0, 0])
        A2_4_label = MathTex(r"b", font_size = 40, color = BLUE).move_to([ 0.2,    0, 0])
        s0_1 = Dot([-6.5,  3, 0], color = BLACK, radius = 0.05)
        s0_2 = Dot([-0.5,  3, 0], color = BLACK, radius = 0.05)
        s0_3 = Dot([-6.5, -3, 0], color = BLACK, radius = 0.05)
        s0_4 = Dot([-0.5, -3, 0], color = BLACK, radius = 0.05)
        s0_5 = Dot([ 6.5,  3, 0], color = BLACK, radius = 0.05)
        s0_6 = Dot([ 0.5,  3, 0], color = BLACK, radius = 0.05)
        s0_7 = Dot([ 6.5, -3, 0], color = BLACK, radius = 0.05)
        s0_8 = Dot([ 0.5, -3, 0], color = BLACK, radius = 0.05)
        s0_1_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-6.8,  3.3, 0])
        s0_2_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-0.2,  3.3, 0])
        s0_3_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-6.8, -3.3, 0])
        s0_4_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([-0.2, -3.3, 0])
        s0_5_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 6.8,  3.3, 0])
        s0_6_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 0.2,  3.3, 0])
        s0_7_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 6.8, -3.3, 0])
        s0_8_label = MathTex(r"s_0", font_size = 40, color = BLACK).move_to([ 0.2, -3.3, 0])
        self.add(S,S_label,
                 Q1,Q2,Q1_label,Q2_label,
                 A1_1,A1_2,A1_3,A1_4,A2_1,A2_2,A2_3,A2_4,
                 A1_1_label,A1_2_label,A1_3_label,A1_4_label,
                 A2_1_label,A2_2_label,A2_3_label,A2_4_label,
                 s0_1,s0_2,s0_3,s0_4,s0_5,s0_6,s0_7,s0_8,
                 s0_1_label,s0_2_label,s0_3_label,s0_4_label,
                 s0_5_label,s0_6_label,s0_7_label,s0_8_label)
