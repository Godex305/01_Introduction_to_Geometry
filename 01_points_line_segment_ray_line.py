from manim import *
config.pixel_height=1080
config.pixel_width=1920
config.frame_height=9
config.frame_width=16

class Slide_1_Intro(Scene):
    def construct(self):
        Intro = Text("Hello Learners")

        Intro.move_to(ORIGIN)

        Intro.scale(2)

        self.play(Write(Intro),run_time=2)

        self.wait()

        self.play(FadeOut(Intro))

class Slide_2_Title(Scene):
    def construct(self):

        lecture_01 = Text("Lecture - 01")

        lecture_01.to_edge(LEFT).shift(RIGHT*0.7+UP*1.2)

        self.play(Write(lecture_01))

        Intro_to_Geo = Text("Introduction to Geometry").scale(2).set_color_by_gradient("#00C9FF", "#92FE9D", "#6A5ACD")

        self.play(Write(Intro_to_Geo))

        Intro_to_Geo.set_z_index(3)

        num_rays = 12

        length = 2.5

        center = np.array([6, 0, 0])

        circle = Circle(radius=1.5,color=BLACK,fill_opacity=1).move_to([6,0,0])

        circle.set_z_index(2)

        rays1 = VGroup()
        for i in range(num_rays):
            angle = 2*PI*i/num_rays
            end_point = center + length*np.array([np.cos(angle), np.sin(angle), 0])

            #  Reverse direction

            ray1 = Line(center,end_point).scale(0.8)

            rays1.add(ray1)

        self.bring_to_back(rays1)
        self.add(circle)

        self.play(*[Create(ray1) for ray1 in rays1], run_time=0.5)

        rays1.set_z_index(1)

        self.play(circle.animate.scale(2),run_time=0.5)

        self.wait()

class Slide_3_Topic_to_be_Covered(Scene):
    def construct(self):
        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"

        title = Text("Topics to be Covered",color=TITLE_COLOR).scale(1.2).to_edge(UP)

        box_1_title = SurroundingRectangle(title,color=YELLOW,buff=0.3)

        self.play(Write(title))

        self.play(Create(box_1_title))

        self.play(FadeOut(box_1_title))

        self.wait(2)

        Line_1 = Tex("We will try to know the ","Definition",","," Properties"," and ","Labeling Procedure ","of :",color=TEXT_COLOR ).scale(0.8)

        Line_1[1].set_color(YELLOW)

        Line_1[3].set_color(YELLOW)

        Line_1[5].set_color(YELLOW)

        Line_1.next_to(title,DOWN*2).to_edge(LEFT).shift(RIGHT*0.5)

        self.play(Write(Line_1))

        self.wait(2)

        points_text = Text(r"Point",color=TEXT_COLOR)

        line_segment_text = Text("Line Segment",color=TEXT_COLOR)

        ray_text = Text("Ray",color=TEXT_COLOR)

        line_text = Text("Line",color=TEXT_COLOR)

        points_text.to_edge(LEFT).shift(RIGHT*2+UP)

        line_segment_text.next_to(points_text,DOWN*3).shift(RIGHT*1.1)

        ray_text.next_to(line_segment_text,DOWN*3.7).shift(LEFT*1.3)

        line_text.next_to(ray_text,DOWN*3.5).shift(RIGHT*0.1)

        self.play(Write(points_text))

        self.wait(0.5)
        # Points Animation
        # Circle Boundary

        circle = Circle(radius=1.7).move_to([3,0,0])

        # three points for naimatiom
        A = Dot(color=YELLOW).move_to([1,1,0])
        B = Dot(color=GREEN).move_to([2,1,0])
        C = Dot(color=RED).move_to([3,1,0])
        # labels of point A B and C

        label_A = MathTex("A").next_to(A, DOWN)
        label_B = MathTex("B").next_to(B, DOWN)
        label_C = MathTex("C").next_to(C, DOWN)
        points = VGroup(A,B,C)
        labels = VGroup(label_A,label_B,label_C)
        self.play(TransformFromCopy(points_text,points),run_time=1)
        self.play(Write(labels))

        # for making labels to move along the points
        label_A.add_updater(lambda m: m.next_to(A, DOWN))
        label_B.add_updater(lambda m: m.next_to(B, DOWN))
        label_C.add_updater(lambda m: m.next_to(C, DOWN))
        # Saving the original positions of the points


        original_positions = [[1,1,0],[2,1,0],[3,1,0]]


        # location of these three points on the circle
        circle_points = [
            circle.point_at_angle(PI),        # left side
            circle.point_at_angle(PI / 2),    # top
            circle.point_at_angle(0),         # right side
        ]



        # animation to move the points on the boundary of the circle
        self.play(
            A.animate.move_to(circle_points[0]),
            B.animate.move_to(circle_points[1]),
            C.animate.move_to(circle_points[2]),
            label_A.animate.next_to(circle_points[0], DOWN),
            label_B.animate.next_to(circle_points[1], DOWN),
            label_C.animate.next_to(circle_points[2], DOWN),
            run_time=2
        )




        # defining the path of each point
        path_A = Arc(
            radius=1.7,
            start_angle=PI,
            angle=TAU,
            arc_center=circle.get_center()
        )

        path_B = Arc(
            radius=1.7,
            start_angle=PI / 2,
            angle=TAU,
            arc_center=circle.get_center()
        )

        path_C = Arc(
            radius=1.7,
            start_angle=0,
            angle=TAU,
            arc_center=circle.get_center()
        )
        # Movement of the points on the circle
        self.play(AnimationGroup(
            MoveAlongPath(A, path_A),
            MoveAlongPath(B, path_B),
            MoveAlongPath(C, path_C), lag_ratio=0),
            rate_func=linear,
            run_time=2
        )
        label_A.clear_updaters()
        label_B.clear_updaters()
        label_C.clear_updaters()
        # Now bringing back to the original positions of the points
        self.play(
            A.animate.move_to(original_positions[0]),
            B.animate.move_to(original_positions[1]),
            C.animate.move_to(original_positions[2]),
            label_A.animate.next_to(original_positions[0], DOWN),
            label_B.animate.next_to(original_positions[1], DOWN),
            label_C.animate.next_to(original_positions[2], DOWN),
            run_time=2
        )
        self.wait(0.5)
        self.play(Write(line_segment_text))
        P = Dot(color=WHITE).move_to([0.5,-0.5,0])
        Q = Dot(color=  WHITE).move_to([3.5,-0.5,0])
        label_P = MathTex("P").next_to(P,DOWN)
        label_Q = MathTex('Q').next_to(Q,DOWN)
        line_segment_point_label = VGroup(label_P,label_Q)
        line_segment_PQ = Line(start = P,end=Q).set_color(RED)
        line_segment = VGroup(P,Q,line_segment_PQ)  
        self.wait(1)
        self.play(TransformFromCopy(line_segment_text,line_segment))
        self.play(Write(line_segment_point_label))
        self.wait()
        self.play(Write(ray_text))
        # animation of the ray
        A = Dot(color=YELLOW).move_to([0.5,-2,0])
        label_A = MathTex("A").next_to(A, DOWN)

        # Length controller
        length = ValueTracker(4)

        # Ray AB (arrow always on right side)
        ray = always_redraw(
            lambda: Arrow(
                start=A.get_center(),
                end=A.get_center() + RIGHT * length.get_value(),
                buff=0,
                color=BLUE
            )
        )

        # Moving point B
        B = always_redraw(
            lambda: Dot(
                A.get_center() + RIGHT * length.get_value()+LEFT*0.5,
                color=YELLOW
            )
        )

        label_B = always_redraw(
            lambda: MathTex("B").next_to(B, DOWN)
        )
        ray_Group = VGroup(ray,A,B,label_A,label_B)
        self.play(TransformFromCopy(ray_text,ray_Group))

        # Animate growth → arrow stays on right
        self.play(length.animate.set_value(5), run_time=1)
        self.play(length.animate.set_value(3), run_time=1)
        self.wait()

        # Line Animations
        self.play(Write(line_text))

        length1 = ValueTracker(1.5)

        X = Dot([0.5, -3, 0], color=RED)
        Y = Dot([3.5, -3, 0], color=RED)

        center = (X.get_center() + Y.get_center()) / 2

        line_xy = always_redraw(
            lambda: DoubleArrow(
                start=center + LEFT * length1.get_value(),
                end=center + RIGHT * length1.get_value(),
                buff=0,
                color=GREEN
            )
        )

        label_X = always_redraw(
            lambda: MathTex("X").next_to(line_xy.get_start(), DOWN)
        )

        label_Y = always_redraw(
            lambda: MathTex("Y").next_to(line_xy.get_end(), DOWN)
        )

        line_Group = VGroup(line_xy, label_X, label_Y)

        self.play(TransformFromCopy(line_text, line_Group))

        # Increase length
        self.play(length1.animate.set_value(2.5), run_time=2)

        # Decrease length
        self.play(length1.animate.set_value(1), run_time=2)
        self.play(length1.animate.set_value(1.5), run_time=2)
        self.wait()
        self.play(FadeOut(*self.mobjects))

class Slide_4_Points(ThreeDScene):
    def construct(self):
        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"

        #plane = NumberPlane()
        #self.add(plane)
        points_Title = Text("POINT",color=TITLE_COLOR)
        points_Title.to_edge(UP)
        points_Title_box = SurroundingRectangle(points_Title,color=YELLOW,buff=0.3)
        self.play(Write(points_Title))
        self.play(Create(points_Title_box))
        self.play(FadeOut(points_Title_box))
        self.wait()
        line = Line(LEFT * 7, RIGHT * 7).next_to(points_Title,DOWN)
        self.play(Create(line))
        self.wait()
        definition_of_point = Text("Definition: ",color=HEADING_COLOR)
        definition_of_point.next_to(points_Title,DOWN*2).to_edge(LEFT).scale(0.7)
        self.play(Write(definition_of_point))
        self.wait()
        definition_point = Text("It is a small dot made by a sharp pencil on a plane surface.",color=TEXT_COLOR).scale(0.7)
        definition_point.next_to(definition_of_point,RIGHT)
        self.play(Write(definition_point))
        Properties_of_point = Text("Properties:",color=HEADING_COLOR).next_to(definition_point,DOWN).to_edge(LEFT).shift(DOWN).scale(0.7)
        self.play(Write(Properties_of_point))
        self.wait()
        properties_point = VGroup(Text("1.    Dimentionless (0D) figure. ",color=TEXT_COLOR),Text("2.    No length, No width, No height.",color=TEXT_COLOR),Text("3.   Provides exact location in space.",color=TEXT_COLOR)).arrange(DOWN).to_edge(LEFT).scale(0.6).shift(LEFT)
        self.play(Write(properties_point[0]))
        self.wait()
        self.add_fixed_in_frame_mobjects(points_Title,definition_of_point,definition_point,Properties_of_point,properties_point[0],line)
        # Simulation of 4D TO 0D
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)

        cube = Cube(side_length=2, fill_opacity=0.4, stroke_width=2, color=BLUE)
        cube.shift(OUT * 0.2)

        cube.move_to([4,2,0])


        self.play(Create(cube))
        #self.play(Rotate(cube, angle=PI, axis=UP), run_time=3)
        edge_l = Line(cube.get_corner(LEFT + DOWN + IN),cube.get_corner(RIGHT + DOWN + IN),)

        edge_b = Line(
            cube.get_corner(RIGHT + DOWN + IN),
            cube.get_corner(RIGHT + UP + IN),
        )

        edge_h = Line(
                cube.get_corner(RIGHT + DOWN + OUT),
                cube.get_corner(RIGHT + UP + OUT),
            )
        l_label=MathTex("l").move_to(edge_l.get_center())
        l_label.shift(DOWN*0.5)
        self.play(Write(l_label))
        self.wait()
        b_label=MathTex("b").move_to(edge_b.get_center())
        b_label.shift(RIGHT*0.5)
        self.play(Write(b_label))
        self.wait()
        h_label=MathTex("h").move_to(edge_h.get_center())
        h_label.shift(RIGHT+DOWN*0.5)
        self.play(Write(h_label))
        self.wait()
        self.play(FadeOut(h_label))
        square = Square(side_length=2.5, color=GREEN)
        square.set_fill(GREEN, opacity=0.3)
        square.move_to([4,2,0])
        square_length = Line(square.get_corner(LEFT + DOWN + IN),square.get_corner(RIGHT + DOWN + IN),)
        square_breath = Line(square.get_corner(RIGHT + DOWN + IN),square.get_corner(RIGHT + UP + IN),)
        square_l_label=MathTex("l").move_to(square_length.get_center())
        square_l_label.shift(DOWN*0.5)
        square_b_label=MathTex("b").move_to(square_breath.get_center())
        square_b_label.shift(RIGHT*0.5)
        self.play(
            AnimationGroup(ReplacementTransform(cube, square),ReplacementTransform(l_label,square_l_label),ReplacementTransform(b_label,square_b_label),lag_ratio=0.1),
            run_time=2
        )
        self.wait()



        line = Line([4,2,0]+LEFT * 2,[4,2,0]+ RIGHT * 2, color=YELLOW).set_stroke(width=6)
        line_length = MathTex("l").move_to(line.get_center())
        line_length.shift(DOWN*0.5)

        self.play(FadeOut(square_b_label))
        self.play(AnimationGroup(
            ReplacementTransform(square, line),ReplacementTransform(square_l_label,line_length),lag_ratio=0.1),
            run_time=2)
        self.wait(1)
        self.play(FadeOut(line_length))
        point = Dot([4,2,0], radius=0.08, color=RED)


        self.play(
            ReplacementTransform(line, point),
            run_time=2
        )
        point.move_to([4.5,-0.5,0])
        self.set_camera_orientation(
            phi=0 * DEGREES,
            theta=-90 * DEGREES,
            run_time=0.5
        )
        self.wait(1)
        self.add_fixed_in_frame_mobjects(properties_point[1])
        properties_point[1].shift(RIGHT*0.5+DOWN*0.3)
        self.play(Write(properties_point[1]))
        self.wait()
        self.add_fixed_in_frame_mobjects(properties_point[2])
        properties_point[2].shift(RIGHT*0.5+DOWN*0.5)
        self.play(Write(properties_point[2]))
        self.wait()
        Labeling_procedure_of_point_heading = Text("Labeling Procedure:",color=HEADING_COLOR).to_edge(LEFT).scale(0.6).shift(DOWN*2.1+LEFT*0.7)
        self.play(Write(Labeling_procedure_of_point_heading))
        self.wait()
        Labeling_procedure_of_point = Text("We can take any capital alphabet of english language to label point.",color=TEXT_COLOR).next_to(Labeling_procedure_of_point_heading,DOWN).scale(0.6).shift(RIGHT*4)
        self.play(Write(Labeling_procedure_of_point))
        self.wait()
        point_name_1 = Tex("A").next_to(point,DOWN)
        self.play(Write(point_name_1))
        self.wait(0.5)
        point_name_2 = Tex('B').next_to(point,DOWN)
        self.play(ReplacementTransform(point_name_1,point_name_2))
        self.wait(0.5)
        point_name_3 = Tex("X").next_to(point,DOWN)
        self.play(ReplacementTransform(point_name_2,point_name_3))
        self.wait(0.5)
        point_name_4 = Tex("Y").next_to(point,DOWN)
        self.wait(0.5)
        self.play(ReplacementTransform(point_name_3,point_name_4))
        self.wait()
        self.play(FadeOut(*self.mobjects))

class Slide_5_Line_Segments(Scene):
    def construct(self):
        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"

        points_Title = Text("LINE SEGMENT",color=TITLE_COLOR)
        points_Title.to_edge(UP)
        points_Title_box = SurroundingRectangle(points_Title,color=YELLOW,buff=0.3)
        self.play(Write(points_Title))
        self.play(Create(points_Title_box))
        self.play(FadeOut(points_Title_box))
        self.wait()
        line = Line(LEFT * 7, RIGHT * 7).next_to(points_Title,DOWN)
        self.play(Create(line))
        self.wait()
        definition_of_line_segment = Text("Definition: ",color=HEADING_COLOR)
        definition_of_line_segment.next_to(points_Title,DOWN*2).to_edge(LEFT).scale(0.7)
        self.play(Write(definition_of_line_segment))
        self.wait()
        definition_line_segment = Text("It is the shortest and straight path joining any two points in a plane.",color=TEXT_COLOR).scale(0.7)
        definition_line_segment.next_to(definition_of_line_segment,RIGHT)
        self.play(Write(definition_line_segment))
        self.wait(2)
        # Simulation of line segmnet

        # Points
        A = Dot(LEFT * 3, color=RED)
        B = Dot(RIGHT * 3, color=RED)

        label_A = MathTex("A").next_to(A, DOWN)
        label_B = MathTex("B").next_to(B, DOWN)

        self.play(Create(A), Create(B), Write(label_A), Write(label_B))

        # Upper curved path
        upper_path = CubicBezier(
            A.get_center(),
            LEFT * 1.5 + UP * 2,
            RIGHT * 1.5 + UP * 2,
            B.get_center(),
            color=YELLOW
        )

        # Lower curved path
        lower_path = CubicBezier(
            A.get_center(),
            LEFT * 1.5 + DOWN * 2,
            RIGHT * 1.5 + DOWN * 2,
            B.get_center(),
            color=BLUE
        )

        # Straight path / line segment
        straight_path = Line(
            A.get_center(),
            B.get_center(),
            color=GREEN
        )

        straight_text = Text("Path 3 (Shortest path)", font_size=28, color=GREEN)
        straight_text.next_to(straight_path, UP)

        # Animate paths
        self.play(Create(upper_path), run_time=2)
        path1_text = Text("Path 1", font_size=28).next_to(upper_path, UP).move_to([0,2,0])
        self.play(Write(path1_text))
        self.wait()
        self.play(Create(lower_path), run_time=2)
        path2_text = Text("Path 2", font_size=28).next_to(lower_path, DOWN).move_to([0,-2,0])
        self.play(Write(path2_text))
        self.wait(1)

        # Show straight line
        self.play(Create(straight_path), Write(straight_text), run_time=2)

        self.wait(1)

        # Fade out curved paths
        self.play(
            FadeOut(upper_path),
            FadeOut(lower_path),
            FadeOut(path1_text),
            FadeOut(path2_text),
        )
        Straight_path_Group = VGroup(A,B,label_A,label_B,straight_path,straight_text)
        self.play(Straight_path_Group.animate.move_to([4,0,0]))
        self.wait(2)
        # Properties of Line Segment

        Properties_of_line_segment = Text("Properties:",color=HEADING_COLOR).next_to(definition_line_segment,DOWN).to_edge(LEFT).shift(DOWN).scale(0.7)
        self.play(Write(Properties_of_line_segment))
        self.wait()
        properties_line_segment = VGroup(Text("1.  It has definite (fixed) length. ",color=TEXT_COLOR),Text("2.    A distinct start and end point.",color=TEXT_COLOR),Text("3.   Cannot be extended in any direction.",color=TEXT_COLOR)).arrange(DOWN).to_edge(LEFT).scale(0.6).shift(LEFT)
        self.play(Write(properties_line_segment[0]))
        self.wait()
        
        properties_line_segment[1].shift(RIGHT*0.2+DOWN*0.3)
        self.play(Write(properties_line_segment[1]))
        self.wait()
        
        properties_line_segment[2].shift(RIGHT*0.8+DOWN*0.5)
        self.play(Write(properties_line_segment[2]))
        self.wait()
        #Labeling Procedure of Line segment
        Labeling_procedure_of_line_segment_heading = Text("Labeling Procedure:",color=HEADING_COLOR).to_edge(LEFT).scale(0.6).shift(DOWN*2.1+LEFT*0.7)
        self.play(Write(Labeling_procedure_of_line_segment_heading))
        self.wait()
        Labeling_procedure_of_line_segment = Paragraph(r"We can label our line segment AB by identifying two distinct end points namely","A and B and denoting the line segment by placing a bar over them.",color=TEXT_COLOR).next_to(Labeling_procedure_of_line_segment_heading,DOWN).scale(0.6).shift(RIGHT*5)
        self.play(Write(Labeling_procedure_of_line_segment),run_time = 4)
        self.wait(2)
        line_segment_AB_name_1 = MathTex(r"\overline{AB}")
        or_text = Text("or")
        line_segment_AB_name_2 = MathTex(r"\overline{BA}")
        Line_name_Group = VGroup(line_segment_AB_name_1,or_text,line_segment_AB_name_2).arrange(RIGHT).move_to([4,-1,0])
        self.play(Write(Line_name_Group))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))

class Slide_6_Ray(Scene):
    def construct(self):
        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"

        #plane = NumberPlane()
        #self.add(plane)
        ray_Title = Text("RAY",color=TITLE_COLOR)
        ray_Title.to_edge(UP)
        ray_Title_box = SurroundingRectangle(ray_Title,color=YELLOW,buff=0.3)
        self.play(Write(ray_Title))
        self.play(Create(ray_Title_box))
        self.play(FadeOut(ray_Title_box))
        self.wait()
        line = Line(LEFT * 7, RIGHT * 7).next_to(ray_Title,DOWN)
        self.play(Create(line))
        self.wait()
        definition_of_ray = Text("Definition: ",color=HEADING_COLOR)
        definition_of_ray.next_to(ray_Title,DOWN*2).to_edge(LEFT).scale(0.7)
        self.play(Write(definition_of_ray))
        self.wait()
        definition_ray = Text("It is obtained by extending a line segment from any one end point.",color=TEXT_COLOR).scale(0.7)
        definition_ray.next_to(definition_of_ray,RIGHT)
        self.play(Write(definition_ray))
        self.wait(2)
        
        A_pos = LEFT * 3
        B_pos = RIGHT * 1

        # Fixed line segment AB
        A = Dot(A_pos, color=RED)
        B = Dot(B_pos, color=RED)
        A.set_z_index(2)
        B.set_z_index(2)
        segment_AB = Line(A_pos, B_pos, color=BLUE)
        segment_AB.set_z_index(0)
        label_A = MathTex("A").next_to(A, DOWN)
        label_B = MathTex("B").next_to(B, DOWN)

        self.play(Create(segment_AB), FadeIn(A, B), Write(label_A), Write(label_B),buff=0.5)

        # Length of dashed extension
        extension_length = ValueTracker(0.1)

        dashed_arrow = always_redraw(
            lambda: DashedVMobject(
                Arrow(
                    start=B.get_center(),
                    end=B.get_center() + RIGHT * extension_length.get_value(),
                    buff=0,
                    color=BLUE,
                    stroke_width=6,
                    max_tip_length_to_length_ratio=0.18,
                ),
                num_dashes=10
            )
        )

        self.add(dashed_arrow)
        dashed_arrow.set_z_index(1)
        # Increase extension
        self.play(extension_length.animate.set_value(5), run_time=2)
        self.wait(2)
        # Decrease extension
        self.play(extension_length.animate.set_value(2), run_time=2)

        self.wait()
        ray_Group = VGroup(A,B,label_A,label_B,segment_AB,dashed_arrow)
        self.play(ray_Group.animate.move_to([3,0,0]))
        self.wait(2)
        Properties_of_ray = Text("Properties:",color=HEADING_COLOR).next_to(definition_ray,DOWN).to_edge(LEFT).shift(DOWN).scale(0.7)
        self.play(Write(Properties_of_ray))
        self.wait()
        properties_ray = VGroup(Text("1.  It has only one end point ",color=TEXT_COLOR),Text("2.    It cannot be measured.",color=TEXT_COLOR),Text("3.   Can be extended in any one direction only.",color=TEXT_COLOR)).arrange(DOWN).to_edge(LEFT).scale(0.6).shift(LEFT*2)
        self.play(Write(properties_ray[0]))
        self.wait()
        
        properties_ray[1].shift(LEFT*0.16+DOWN*0.3)
        self.play(Write(properties_ray[1]))
        self.wait()
        
        properties_ray[2].shift(RIGHT*1.5+DOWN*0.5)
        self.play(Write(properties_ray[2]))
        self.wait()
        #Labeling Procedure of Line segment
        Labeling_procedure_of_ray_heading = Text("Labeling Procedure:",color=HEADING_COLOR).to_edge(LEFT).scale(0.6).shift(DOWN*1.8+LEFT*0.7)
        self.play(Write(Labeling_procedure_of_ray_heading))
        self.wait()
        Labeling_procedure_of_ray = Paragraph(r"We can label our ray by identifying its end point and one other point on the ray.","A ray is denoted by a symbol of small arrow pointing right,"," placed above two capital letters.",color=TEXT_COLOR).next_to(Labeling_procedure_of_ray_heading,DOWN).scale(0.6).shift(RIGHT*5)
        self.play(Write(Labeling_procedure_of_ray),run_time = 5)
        self.wait(2)
        ray_AB_name = MathTex(r"\overrightarrow{AB}",color=TEXT_COLOR).move_to([2,1,0])
        self.play(Write(ray_AB_name))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))

class Slide_7_Line(Scene):
        def construct(self):
            TITLE_COLOR = WHITE
            HEADING_COLOR = YELLOW
            TEXT_COLOR = "#E6E6E6"

            #plane = NumberPlane()
            #self.add(plane)
            line_Title = Text("LINE",color=TITLE_COLOR)
            line_Title.to_edge(UP)
            line_Title_box = SurroundingRectangle(line_Title,color=YELLOW,buff=0.3)
            self.play(Write(line_Title))
            self.play(Create(line_Title_box))
            self.play(FadeOut(line_Title_box))
            self.wait()
            line = Line(LEFT * 7, RIGHT * 7).next_to(line_Title,DOWN)
            self.play(Create(line))
            self.wait()
            definition_of_line = Text("Definition: ",color=HEADING_COLOR)
            definition_of_line.next_to(line_Title,DOWN*2).to_edge(LEFT).scale(0.7)
            self.play(Write(definition_of_line))
            self.wait()
            definition_line = Text("It is obtained by extending a line segment from both the end point.",color=TEXT_COLOR).scale(0.7)
            definition_line.next_to(definition_of_line,RIGHT)
            self.play(Write(definition_line))
            self.wait(2)
            
            A_pos = LEFT * 2
            B_pos = RIGHT * 1

            # Fixed line segment AB
            A = Dot(A_pos, color=RED)
            B = Dot(B_pos, color=RED)
            A.set_z_index(2)
            B.set_z_index(2)
            segment_AB = Line(A_pos, B_pos, color=BLUE)
            segment_AB.set_z_index(0)
            label_A = MathTex("A").next_to(A, DOWN)
            label_B = MathTex("B").next_to(B, DOWN)

            self.play(Create(segment_AB), FadeIn(A, B), Write(label_A), Write(label_B),buff=0.5)

            # Length of dashed extension
            extension_length = ValueTracker(0.1)

            dashed_arrow_right = always_redraw(
                lambda: DashedVMobject(
                    Arrow(
                        start=B.get_center(),
                        end=B.get_center() + RIGHT * extension_length.get_value(),
                        buff=0,
                        color=BLUE,
                        stroke_width=6,
                        max_tip_length_to_length_ratio=0.18,
                    ),
                    num_dashes=10
                )
            )
            dashed_arrow_left = always_redraw(
                lambda: DashedVMobject(
                    Arrow(
                        start=A.get_center(),
                        end=A.get_center() + LEFT * extension_length.get_value(),
                        buff=0,
                        color=BLUE,
                        stroke_width=6,
                        max_tip_length_to_length_ratio=0.18,
                    ),
                    num_dashes=10
                )
            )
            self.add(dashed_arrow_right)
            self.add(dashed_arrow_left)
            dashed_arrow_right.set_z_index(1)
            dashed_arrow_left.set_z_index(1)
            # Increase extension
            self.play(extension_length.animate.set_value(5), run_time=2)
            self.wait(2)
            # Decrease extension
            self.play(extension_length.animate.set_value(2), run_time=2)

            self.wait()
            line_Group = VGroup(A,B,label_A,label_B,segment_AB,dashed_arrow_right,dashed_arrow_left)
            self.play(line_Group.animate.move_to([3,0,0]))
            self.wait(2)
            Properties_of_line= Text("Properties:",color=HEADING_COLOR).next_to(definition_line,DOWN).to_edge(LEFT).shift(DOWN).scale(0.7)
            self.play(Write(Properties_of_line))
            self.wait()
            properties_line = VGroup(Text("1.  It has no end point ",color=TEXT_COLOR),Text("2.    It cannot be measured.",color=TEXT_COLOR),Text("3.   Can be extended in both direction.",color=TEXT_COLOR)).arrange(DOWN).to_edge(LEFT).scale(0.6).shift(LEFT*2)
            self.play(Write(properties_line[0]))
            self.wait()
            
            properties_line[1].shift(RIGHT*0.4+DOWN*0.3)
            self.play(Write(properties_line[1]))
            self.wait()
            
            properties_line[2].shift(RIGHT*1.4+DOWN*0.5)
            self.play(Write(properties_line[2]))
            self.wait()
            #Labeling Procedure of Line segment
            Labeling_procedure_of_line_heading = Text("Labeling Procedure:",color=HEADING_COLOR).to_edge(LEFT).scale(0.6).shift(DOWN*1.8+LEFT*0.7)
            self.play(Write(Labeling_procedure_of_line_heading))
            self.wait()
            Labeling_procedure_of_line = Paragraph(r"We can label our line by identifying the end point line segment AB","A ray is denoted by a symbol of small bidirectional arrow,"," placed above two capital letters.",color=TEXT_COLOR).next_to(Labeling_procedure_of_line_heading,DOWN).scale(0.6).shift(RIGHT*4)
            self.play(Write(Labeling_procedure_of_line),run_time = 5)
            self.wait(2)
            ray_AB_name = MathTex(r"\overleftrightarrow{AB}").move_to([3,1,0])
            self.play(Write(ray_AB_name))
            self.wait(2)
            self.play(FadeOut(*self.mobjects))

class Slide_8_Outro(Scene):
    def construct(self):
        Outro_text = Text("Thanks for Watching").scale(2)
        self.play(Write(Outro_text))
        self.wait()
        self.play(FadeOut(Outro_text))

class Thumbhnail(Scene):
    def construct(self):
        lecture_01 = Text("Lecture - 01")

        lecture_01.to_edge(LEFT).shift(RIGHT*0.7+UP*1.2)

        self.add(lecture_01)

        Intro_to_Geo = Text("Introduction to Geometry").scale(2).set_color_by_gradient("#00C9FF", "#92FE9D", "#6A5ACD")

        self.add(Intro_to_Geo)
        p_ls_r_l = Text("Point • Line • Ray • Segment",font_size=40).shift(DOWN*2)
        box = SurroundingRectangle(p_ls_r_l,color=YELLOW,corner_radius=0.2,buff=0.3)
        self.add(p_ls_r_l)
        self.add(box)