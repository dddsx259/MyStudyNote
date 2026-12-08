# Torus Knot
from math import *
from manim import *
TESTING = False
class Torus_knot(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 50*DEGREES,
                                    theta = 30*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 3
        n = 2
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K = Surface(k,
                    u_range = [0,2*pi],
                    v_range = [0,2*pi],
                    resolution = 100,
                    fill_color = BLUE,
                    stroke_color = BLUE)
        self.add(axes, axes_labels, torus, K)
        
class Three_Two_Torus_knot_view_1(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 50*DEGREES,
                                    theta = 30*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 3
        n = 2
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K_1 = Surface(k,
                      u_range = [0*pi/3,2*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = RED,
                      stroke_color = RED)
        K_2 = Surface(k,
                      u_range = [2*pi/3,4*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = ORANGE,
                      stroke_color = ORANGE)
        K_3 = Surface(k,
                      u_range = [4*pi/3,6*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = BLUE,
                      stroke_color = BLUE)
        self.add(axes, axes_labels, torus, K_1, K_2, K_3)

class Three_Two_Torus_knot_view_2(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 0*DEGREES,
                                    theta = 0*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 3
        n = 2
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K_1 = Surface(k,
                      u_range = [0*pi/3,2*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = RED,
                      stroke_color = RED)
        K_2 = Surface(k,
                      u_range = [2*pi/3,4*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = ORANGE,
                      stroke_color = ORANGE)
        K_3 = Surface(k,
                      u_range = [4*pi/3,6*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = BLUE,
                      stroke_color = BLUE)
        self.add(axes, axes_labels, torus, K_1, K_2, K_3)

class Three_Two_Torus_knot_view_1(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 50*DEGREES,
                                    theta = 30*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 3
        n = 2
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K_1 = Surface(k,
                      u_range = [0*pi/3,2*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = RED,
                      stroke_color = RED)
        K_2 = Surface(k,
                      u_range = [2*pi/3,4*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = ORANGE,
                      stroke_color = ORANGE)
        K_3 = Surface(k,
                      u_range = [4*pi/3,6*pi/3],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = BLUE,
                      stroke_color = BLUE)
        self.add(axes, axes_labels, torus, K_1, K_2, K_3)

class Four_Three_Torus_knot_view_1(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 50*DEGREES,
                                    theta = 30*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 4
        n = 3
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K_1 = Surface(k,
                      u_range = [0*pi/4,2*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = RED,
                      stroke_color = RED)
        K_2 = Surface(k,
                      u_range = [2*pi/4,4*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = ORANGE,
                      stroke_color = ORANGE)
        K_3 = Surface(k,
                      u_range = [4*pi/4,6*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = BLUE,
                      stroke_color = BLUE)
        K_4 = Surface(k,
                      u_range = [6*pi/4,8*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = PURPLE,
                      stroke_color = PURPLE)
        self.add(axes, axes_labels, torus, K_1, K_2, K_3, K_4)

class Four_Three_Torus_knot_view_2(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 0*DEGREES,
                                    theta = 0*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 4
        n = 3
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K_1 = Surface(k,
                      u_range = [0*pi/4,2*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = RED,
                      stroke_color = RED)
        K_2 = Surface(k,
                      u_range = [2*pi/4,4*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = ORANGE,
                      stroke_color = ORANGE)
        K_3 = Surface(k,
                      u_range = [4*pi/4,6*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = BLUE,
                      stroke_color = BLUE)
        K_4 = Surface(k,
                      u_range = [6*pi/4,8*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      fill_color = PURPLE,
                      stroke_color = PURPLE)
        self.add(axes, axes_labels, torus, K_1, K_2, K_3, K_4)

class Deformed_Q1_view_1(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 50*DEGREES,
                                    theta = 30*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 4
        n = 3
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K_1 = Surface(k,
                      u_range = [0*pi/4,2*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [RED],
                      stroke_color = RED)
        K_2 = Surface(k,
                      u_range = [2*pi/4,4*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [ORANGE],
                      stroke_color = ORANGE)
        K_3 = Surface(k,
                      u_range = [4*pi/4,6*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [BLUE],
                      stroke_color = BLUE)
        K_4 = Surface(k,
                      u_range = [6*pi/4,8*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [PURPLE],
                      stroke_color = PURPLE)
        def l(u,v):
            r = 2+v*cos(n*u+pi/m)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -v*sin(n*u+pi/m)
            return [x, y, z]
        L_1 = Surface(l,
                      u_range = [0*pi/4,2*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [RED],
                      stroke_color = RED).set_opacity(0.7)
        L_2 = Surface(l,
                      u_range = [2*pi/4,4*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [ORANGE],
                      stroke_color = ORANGE).set_opacity(0.7)
        L_3 = Surface(l,
                      u_range = [4*pi/4,6*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [BLUE],
                      stroke_color = BLUE).set_opacity(0.7)
        L_4 = Surface(l,
                      u_range = [6*pi/4,8*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [PURPLE],
                      stroke_color = PURPLE).set_opacity(0.7)
        self.add(axes, axes_labels, torus, K_1, K_2, K_3, K_4, L_1, L_2, L_3, L_4)

class Deformed_Q1_view_2(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi = 0*DEGREES,
                                    theta = 0*DEGREES)
        axes = ThreeDAxes(x_range = [-4, 4, 1],
                          x_length = 8,
                          y_range = [-4, 4, 1],
                          y_length = 8,
                          z_range = [-2, 2, 1],
                          z_length = 4,
                          tips = False,
                          axis_config = {"include_numbers" : True}).set_color(BLACK)
        axes_labels = axes.get_axis_labels().set_color(BLACK)
        torus = Torus(major_radius = 2,
                      minor_radius = 1,
                      resolution = 200).set_fill(GREY).set_opacity(0.7)
        m = 4
        n = 3
        def k(u,v):
            r = 2+1.2*cos(n*u)+0.05*cos(n*u+v)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -1.2*sin(n*u)-0.05*sin(n*u+v)
            return [x, y, z]
        K_1 = Surface(k,
                      u_range = [0*pi/4,2*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [RED],
                      stroke_color = RED)
        K_2 = Surface(k,
                      u_range = [2*pi/4,4*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [ORANGE],
                      stroke_color = ORANGE)
        K_3 = Surface(k,
                      u_range = [4*pi/4,6*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [BLUE],
                      stroke_color = BLUE)
        K_4 = Surface(k,
                      u_range = [6*pi/4,8*pi/4],
                      v_range = [0,2*pi],
                      resolution = 100,
                      checkerboard_colors = [PURPLE],
                      stroke_color = PURPLE)
        def l(u,v):
            r = 2+v*cos(n*u+pi/m)
            x = r*cos(m*u)
            y = r*sin(m*u)
            z = -v*sin(n*u+pi/m)
            return [x, y, z]
        L_1 = Surface(l,
                      u_range = [0*pi/4,2*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [RED],
                      stroke_color = RED).set_opacity(0.7)
        L_2 = Surface(l,
                      u_range = [2*pi/4,4*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [ORANGE],
                      stroke_color = ORANGE).set_opacity(0.7)
        L_3 = Surface(l,
                      u_range = [4*pi/4,6*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [BLUE],
                      stroke_color = BLUE).set_opacity(0.7)
        L_4 = Surface(l,
                      u_range = [6*pi/4,8*pi/4],
                      v_range = [0,1.25],
                      resolution = 100,
                      checkerboard_colors = [PURPLE],
                      stroke_color = PURPLE).set_opacity(0.7)
        self.add(axes, axes_labels, torus, K_1, K_2, K_3, K_4, L_1, L_2, L_3, L_4)
