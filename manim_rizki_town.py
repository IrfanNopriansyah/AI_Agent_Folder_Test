from manim import *
import numpy as np

config.pixel_height = 1920
config.pixel_width = 1080
config.frame_rate = 30
config.background_color = "#FFF8F0"

PASTEL_BG = "#FFF8F0"
GRAY_CITIZEN = "#9CA3AF"
RIZKI_TEAL = "#14B8A6"
RIZKI_HAIR = "#374151"
PIZZA_ORANGE = "#FB923C"
BATH_PINK = "#F472B6"
STEAM_BLUE = "#60A5FA"
CAT_ORANGE = "#F97316"
TROPHY_GOLD = "#FBBF24"
CONFETTI_COLORS = ["#F472B6", "#60A5FA", "#FBBF24", "#34D399", "#FB923C", "#A78BFA"]

def make_blocky_person(color=GRAY_CITIZEN, height=2.2, width=1.2, hair_color=None):
    """Create a blocky toy-like person from rectangles."""
    body = RoundedRectangle(
        width=width, height=height*0.65,
        corner_radius=0.15, fill_color=color, fill_opacity=1, stroke_width=0
    )
    head = RoundedRectangle(
        width=width*0.9, height=height*0.35,
        corner_radius=0.18, fill_color=color, fill_opacity=1, stroke_width=0
    ).next_to(body, UP, buff=0)
    
    # Eyes - two small squares
    eye_size = 0.12
    eye_y = head.get_top()[1] - 0.28
    left_eye = Square(side_length=eye_size, fill_color=BLACK, fill_opacity=1, stroke_width=0).move_to([head.get_center()[0] - 0.22, eye_y, 0])
    right_eye = Square(side_length=eye_size, fill_color=BLACK, fill_opacity=1, stroke_width=0).move_to([head.get_center()[0] + 0.22, eye_y, 0])
    
    # Mouth - small line
    mouth = Line(
        start=[head.get_center()[0] - 0.12, eye_y - 0.18, 0],
        end=[head.get_center()[0] + 0.12, eye_y - 0.18, 0],
        stroke_width=3, color=BLACK
    )
    
    person = VGroup(body, head, left_eye, right_eye, mouth)
    
    if hair_color:
        hair = RoundedRectangle(
            width=width*1.0, height=height*0.18,
            corner_radius=0.12, fill_color=hair_color, fill_opacity=1, stroke_width=0
        ).next_to(head, UP, buff=0)
        person.add(hair)
        # move eyes/mouth down slightly
        for m in [left_eye, right_eye, mouth]:
            m.shift(DOWN * 0.05)
    
    return person

def make_citizen_army(n=8, spacing=1.6):
    """Create a row of identical gray citizens."""
    army = VGroup()
    for i in range(n):
        c = make_blocky_person(GRAY_CITIZEN)
        c.move_to([(i - (n-1)/2) * spacing, 0, 0])
        army.add(c)
    return army

class RizkiTown(Scene):
    def construct(self):
        # === TIMING MAP (seconds) ===
        # 0-1.5   : Intro title
        # 1.5-6   : Scene 1 - Bangun pagi
        # 6-10.5  : Scene 2 - Sarapan
        # 10.5-15 : Scene 3 - Mandi
        # 15-19.5 : Scene 4 - Komuter
        # 19.5-24 : Scene 5 - Kemenangan kecil
        # 24-30   : Outro
        
        self.camera.background_color = PASTEL_BG
        
        # ===== INTRO =====
        title = Text("In This Town: Rizki", font_size=64, weight=BOLD, color="#1F2937")
        subtitle = Text("Di kota ini, semua orang... kecuali aku", font_size=36, color="#6B7280")
        intro_group = VGroup(title, subtitle).arrange(DOWN, buff=0.3)
        self.play(FadeIn(intro_group, shift=UP*0.3), run_time=1)
        self.wait(0.5)
        self.play(FadeOut(intro_group), run_time=0.5)
        
        # ===== SCENE 1: BANGUN PAGI =====
        # Left side: citizens waking up at 5 AM
        # Right side: Rizki sleeping
        
        # Citizens
        citizens_1 = make_citizen_army(6, spacing=1.5)
        citizens_1.shift(LEFT * 3.5 + UP * 1.2)
        
        # Alarm clocks above citizens
        alarms = VGroup()
        for c in citizens_1:
            alarm = VGroup(
                Circle(radius=0.25, fill_color="#FEF3C7", fill_opacity=1, stroke_color="#F59E0B", stroke_width=3),
                Text("5:00", font_size=20, weight=BOLD, color="#92400E").scale(0.7)
            ).arrange(DOWN, buff=0.05)
            alarm.next_to(c, UP, buff=0.3)
            alarms.add(alarm)
        
        # Rizki sleeping
        rizki_sleep = make_blocky_person(RIZKI_TEAL, hair_color=RIZKI_HAIR)
        rizki_sleep.scale(1.3).shift(RIGHT * 3.5 + UP * 1.2)
        # Closed eyes
        rizki_sleep[2].become(Line(
            start=[rizki_sleep[2].get_center()[0] - 0.12, rizki_sleep[2].get_center()[1], 0],
            end=[rizki_sleep[2].get_center()[0] + 0.12, rizki_sleep[2].get_center()[1], 0],
            stroke_width=4, color=BLACK
        ))
        rizki_sleep[3].become(Line(
            start=[rizki_sleep[3].get_center()[0] - 0.12, rizki_sleep[3].get_center()[1], 0],
            end=[rizki_sleep[3].get_center()[0] + 0.12, rizki_sleep[3].get_center()[1], 0],
            stroke_width=4, color=BLACK
        ))
        
        # Zzz bubbles
        zzz = VGroup(
            Text("z", font_size=28, color="#9CA3AF"),
            Text("z", font_size=22, color="#9CA3AF"),
            Text("z", font_size=16, color="#9CA3AF")
        ).arrange(UP, buff=0.1, aligned_edge=RIGHT).next_to(rizki_sleep, UP+RIGHT, buff=0.3)
        
        # Labels
        label_citizens = Text("Semua orang bangun jam 5 pagi", font_size=30, color="#374151").next_to(citizens_1, DOWN, buff=0.5)
        label_rizki = Text("Kecuali aku", font_size=36, weight=BOLD, color=RIZKI_TEAL).next_to(rizki_sleep, DOWN, buff=0.5)
        
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP*0.3) for c in citizens_1], lag_ratio=0.1),
            LaggedStart(*[FadeIn(a) for a in alarms], lag_ratio=0.1),
            run_time=1.5
        )
        self.play(FadeIn(rizki_sleep, shift=UP*0.3), FadeIn(zzz), run_time=1)
        self.play(Write(label_citizens), Write(label_rizki), run_time=0.8)
        self.wait(0.5)
        
        # HUSS HUSS HUSS
        huss_text = Text("Huss, huss, huss", font_size=44, weight=BOLD, color="#EF4444")
        huss_text.move_to(ORIGIN)
        self.play(
            FadeOut(label_citizens), FadeOut(label_rizki),
            FadeIn(huss_text, scale=1.5),
            run_time=0.5
        )
        self.wait(0.3)
        self.play(FadeOut(huss_text, scale=0.7), run_time=0.3)
        
        # Clear scene 1
        self.play(
            *[FadeOut(m) for m in [citizens_1, alarms, rizki_sleep, zzz]],
            run_time=0.6
        )
        
        # ===== SCENE 2: SARAPAN =====
        # Citizens eating rice
        citizens_2 = make_citizen_army(6, spacing=1.5)
        citizens_2.shift(LEFT * 3.5 + UP * 1.2)
        
        rice_bowls = VGroup()
        for c in citizens_2:
            bowl = VGroup(
                RoundedRectangle(width=0.7, height=0.5, corner_radius=0.1, fill_color="#FEF3C7", fill_opacity=1, stroke_color="#F59E0B", stroke_width=2),
                RoundedRectangle(width=0.6, height=0.15, corner_radius=0.05, fill_color="#FDE68A", fill_opacity=1, stroke_width=0).shift(UP*0.02)
            )
            bowl.next_to(c, RIGHT, buff=0.3).shift(DOWN*0.3)
            rice_bowls.add(bowl)
            # Steam lines
            steam = VGroup(
                Line(UP*0.1, UP*0.4, stroke_width=2, color="#FDE68A").shift(bowl.get_top() + LEFT*0.15),
                Line(UP*0.1, UP*0.45, stroke_width=2, color="#FDE68A").shift(bowl.get_top() + RIGHT*0.15),
            )
            rice_bowls.add(steam)
        
        # Rizki with cold pizza
        rizki_pizza = make_blocky_person(RIZKI_TEAL, hair_color=RIZKI_HAIR)
        rizki_pizza.scale(1.3).shift(RIGHT * 3.5 + UP * 1.2)
        
        pizza = VGroup(
            Polygon(
                [0, 0, 0], [0.5, 0, 0], [0.4, 0.35, 0], [-0.1, 0.35, 0],
                fill_color=PIZZA_ORANGE, fill_opacity=1, stroke_width=0
            ),
            # Pepperoni dots
            *[Circle(radius=0.05, fill_color="#DC2626", fill_opacity=1, stroke_width=0).shift([0.1, 0.1, 0]),
              Circle(radius=0.05, fill_color="#DC2626", fill_opacity=1, stroke_width=0).shift([0.3, 0.15, 0]),
              Circle(radius=0.05, fill_color="#DC2626", fill_opacity=1, stroke_width=0).shift([0.2, 0.25, 0])]
        )
        pizza.next_to(rizki_pizza, RIGHT, buff=0.3).shift(DOWN*0.3)
        
        # "Kemarin" label on pizza
        pizza_label = Text("Sisa\nkemarin", font_size=20, color="#9CA3AF", line_spacing=0.8).next_to(pizza, DOWN, buff=0.1)
        
        label_citizens_2 = Text("Semua orang sarapan nasi hangat", font_size=30, color="#374151").next_to(citizens_2, DOWN, buff=0.5)
        label_rizki_2 = Text("Kecuali aku", font_size=36, weight=BOLD, color=RIZKI_TEAL).next_to(rizki_pizza, DOWN, buff=0.5)
        
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP*0.3) for c in citizens_2], lag_ratio=0.1),
            LaggedStart(*[FadeIn(b) for b in rice_bowls], lag_ratio=0.1),
            run_time=1.5
        )
        self.play(FadeIn(rizki_pizza), FadeIn(pizza), FadeIn(pizza_label), run_time=1)
        self.play(Write(label_citizens_2), Write(label_rizki_2), run_time=0.8)
        self.wait(0.5)
        
        huss_text_2 = Text("Huss, huss, huss", font_size=44, weight=BOLD, color="#EF4444").move_to(ORIGIN)
        self.play(FadeOut(label_citizens_2), FadeOut(label_rizki_2), FadeIn(huss_text_2, scale=1.5), run_time=0.5)
        self.wait(0.3)
        self.play(FadeOut(huss_text_2, scale=0.7), run_time=0.3)
        
        self.play(*[FadeOut(m) for m in [citizens_2, rice_bowls, rizki_pizza, pizza, pizza_label]], run_time=0.6)
        
        # ===== SCENE 3: MANDI =====
        # Citizens cold shower
        citizens_3 = make_citizen_army(6, spacing=1.5)
        citizens_3.shift(LEFT * 3.5 + UP * 1.2)
        
        showers = VGroup()
        for c in citizens_3:
            shower = VGroup(
                # Shower head
                RoundedRectangle(width=0.6, height=0.15, corner_radius=0.05, fill_color="#6B7280", fill_opacity=1, stroke_width=0),
                # Water streams
                *[Line(UP*0.05, DOWN*0.7, stroke_width=3, color=STEAM_BLUE).shift(RIGHT*(i-1)*0.15) for i in range(5)]
            ).arrange(DOWN, buff=0)
            shower.next_to(c, UP, buff=0.1).shift(RIGHT*0.5)
            showers.add(shower)
            # Shivering effect - blue tint overlay
            shiver = c.copy().set_color("#BFDBFE").set_opacity(0.4)
            c.add(shiver)
        
        # Rizki in hot bath
        rizki_bath = make_blocky_person(RIZKI_TEAL, hair_color=RIZKI_HAIR)
        rizki_bath.scale(1.3).shift(RIGHT * 3.5 + UP * 1.2)
        
        tub = RoundedRectangle(width=2.2, height=1.3, corner_radius=0.3, fill_color=BATH_PINK, fill_opacity=0.3, stroke_color="#EC4899", stroke_width=4)
        tub.move_to(rizki_bath.get_center() + DOWN*0.6)
        water = RoundedRectangle(width=1.9, height=0.7, corner_radius=0.2, fill_color=BATH_PINK, fill_opacity=0.6, stroke_width=0)
        water.move_to(tub.get_center() + UP*0.15)
        
        # Rubber duck
        duck = VGroup(
            Circle(radius=0.25, fill_color="#FDE047", fill_opacity=1, stroke_width=0),
            Circle(radius=0.12, fill_color="#FDE047", fill_opacity=1, stroke_width=0).shift(UP*0.25 + RIGHT*0.15),
            Triangle().scale(0.06).set_fill("#F59E0B", 1).set_stroke(width=0).shift(UP*0.25 + RIGHT*0.22 + DOWN*0.02),
            Circle(radius=0.02, fill_color=BLACK, fill_opacity=1, stroke_width=0).shift(UP*0.3 + RIGHT*0.1),
        ).move_to(tub.get_center() + RIGHT*0.7 + UP*0.2)
        
        # Steam from hot bath
        steam_lines = VGroup()
        for i in range(5):
            line = VMobject()
            line.set_points_smoothly([
                tub.get_top() + LEFT*0.7 + RIGHT*i*0.35 + UP*0.1,
                tub.get_top() + LEFT*0.7 + RIGHT*i*0.35 + UP*0.6 + LEFT*0.1,
                tub.get_top() + LEFT*0.7 + RIGHT*i*0.35 + UP*1.0,
            ])
            line.set_stroke("#FCE7F3", 3)
            steam_lines.add(line)
        
        # Peeling skin effect - little rectangles falling off
        peel_bits = VGroup()
        for i in range(8):
            bit = Square(side_length=0.08, fill_color="#FECACA", fill_opacity=1, stroke_width=0)
            bit.move_to(rizki_bath.get_center() + np.array([np.random.uniform(-0.8, 0.8), np.random.uniform(-0.5, 0.8), 0]))
            peel_bits.add(bit)
        
        label_citizens_3 = Text("Semua orang mandi air dingin biar segar", font_size=30, color="#374151").next_to(citizens_3, DOWN, buff=0.5)
        label_rizki_3 = Text("Kecuali aku", font_size=36, weight=BOLD, color=RIZKI_TEAL).next_to(rizki_bath, DOWN, buff=0.5)
        
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP*0.3) for c in citizens_3], lag_ratio=0.1),
            LaggedStart(*[FadeIn(s) for s in showers], lag_ratio=0.1),
            run_time=1.5
        )
        self.play(FadeIn(tub), FadeIn(water), FadeIn(rizki_bath), FadeIn(duck), FadeIn(steam_lines), FadeIn(peel_bits), run_time=1)
        self.play(Write(label_citizens_3), Write(label_rizki_3), run_time=0.8)
        self.wait(0.5)
        
        huss_text_3 = Text("Huss, huss, huss", font_size=44, weight=BOLD, color="#EF4444").move_to(ORIGIN)
        self.play(FadeOut(label_citizens_3), FadeOut(label_rizki_3), FadeIn(huss_text_3, scale=1.5), run_time=0.5)
        self.wait(0.3)
        self.play(FadeOut(huss_text_3, scale=0.7), run_time=0.3)
        
        self.play(*[FadeOut(m) for m in [citizens_3, showers, tub, water, rizki_bath, duck, steam_lines, peel_bits]], run_time=0.6)
        
        # ===== SCENE 4: KOMUTER =====
        # Citizens on scooters
        citizens_4 = make_citizen_army(6, spacing=1.5)
        citizens_4.shift(LEFT * 3.5 + UP * 1.2)
        
        scooters = VGroup()
        for c in citizens_4:
            scooter = VGroup(
                # Body
                RoundedRectangle(width=1.0, height=0.4, corner_radius=0.1, fill_color="#4B5563", fill_opacity=1, stroke_width=0),
                # Wheels
                Circle(radius=0.18, fill_color="#1F2937", fill_opacity=1, stroke_width=0).shift(LEFT*0.35 + DOWN*0.3),
                Circle(radius=0.18, fill_color="#1F2937", fill_opacity=1, stroke_width=0).shift(RIGHT*0.35 + DOWN*0.3),
                # Handlebars
                Line(DOWN*0.1, UP*0.4, stroke_width=4, color="#374151").shift(LEFT*0.4),
            )
            scooter.next_to(c, DOWN, buff=0.05)
            scooters.add(scooter)
            c.add(scooter)
        
        # Rizki floating on cat cloud
        rizki_work = make_blocky_person(RIZKI_TEAL, hair_color=RIZKI_HAIR)
        rizki_work.scale(1.2).shift(RIGHT * 3.5 + UP * 2.5)
        
        # Cat cloud
        cat_cloud = VGroup(
            # Body
            Ellipse(width=2.8, height=1.6, fill_color=CAT_ORANGE, fill_opacity=0.9, stroke_width=0),
            # Ears
            Triangle().scale(0.3).set_fill(CAT_ORANGE, 1).set_stroke(width=0).rotate(-PI/6).shift(LEFT*1.1 + UP*0.7),
            Triangle().scale(0.3).set_fill(CAT_ORANGE, 1).set_stroke(width=0).rotate(PI/6).shift(RIGHT*1.1 + UP*0.7),
            # Face
            Circle(radius=0.12, fill_color=BLACK, fill_opacity=1, stroke_width=0).shift(LEFT*0.4 + UP*0.1),
            Circle(radius=0.12, fill_color=BLACK, fill_opacity=1, stroke_width=0).shift(RIGHT*0.4 + UP*0.1),
            # Whiskers
            Line(LEFT*0.3, LEFT*0.7, stroke_width=2, color="#92400E").shift(UP*0.05),
            Line(LEFT*0.3, LEFT*0.7, stroke_width=2, color="#92400E").shift(UP*0.05 + DOWN*0.1),
            Line(LEFT*0.3, LEFT*0.7, stroke_width=2, color="#92400E").shift(UP*0.05 + DOWN*0.2),
            Line(RIGHT*0.3, RIGHT*0.7, stroke_width=2, color="#92400E").shift(UP*0.05),
            Line(RIGHT*0.3, RIGHT*0.7, stroke_width=2, color="#92400E").shift(UP*0.05 + DOWN*0.1),
            Line(RIGHT*0.3, RIGHT*0.7, stroke_width=2, color="#92400E").shift(UP*0.05 + DOWN*0.2),
        )
        cat_cloud.move_to(rizki_work.get_center() + DOWN*1.3)
        
        # Laptop
        laptop = VGroup(
            RoundedRectangle(width=1.0, height=0.6, corner_radius=0.05, fill_color="#1F2937", fill_opacity=1, stroke_width=0),
            RoundedRectangle(width=0.9, height=0.5, corner_radius=0.03, fill_color="#3B82F6", fill_opacity=1, stroke_width=0).shift(UP*0.02),
        ).next_to(rizki_work, LEFT, buff=0.2).shift(DOWN*0.1)
        
        label_citizens_4 = Text("Semua orang naik motor ke kantor", font_size=30, color="#374151").next_to(citizens_4, DOWN, buff=0.5)
        label_rizki_4 = Text("Kecuali aku", font_size=36, weight=BOLD, color=RIZKI_TEAL).next_to(rizki_work, DOWN, buff=0.8)
        
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP*0.3) for c in citizens_4], lag_ratio=0.1),
            run_time=1.5
        )
        self.play(FadeIn(cat_cloud), FadeIn(rizki_work), FadeIn(laptop), run_time=1)
        self.play(Write(label_citizens_4), Write(label_rizki_4), run_time=0.8)
        self.wait(0.5)
        
        huss_text_4 = Text("Huss, huss, huss", font_size=44, weight=BOLD, color="#EF4444").move_to(ORIGIN)
        self.play(FadeOut(label_citizens_4), FadeOut(label_rizki_4), FadeIn(huss_text_4, scale=1.5), run_time=0.5)
        self.wait(0.3)
        self.play(FadeOut(huss_text_4, scale=0.7), run_time=0.3)
        
        self.play(*[FadeOut(m) for m in [citizens_4, cat_cloud, rizki_work, laptop]], run_time=0.6)
        
        # ===== SCENE 5: KEMENANGAN KECIL =====
        # Rizki back in bed - winning
        rizki_win = make_blocky_person(RIZKI_TEAL, hair_color=RIZKI_HAIR)
        rizki_win.scale(1.5).move_to(ORIGIN + UP*0.5)
        # Happy eyes - stars
        def make_star(center, size=0.12):
            return Polygon(*[np.array([np.cos(a)*size, np.sin(a)*size, 0]) for a in np.linspace(0, 2*PI, 5, endpoint=False)]).set_fill("#FBBF24", 1).set_stroke(width=0).move_to(center)
        
        star_eye_l = make_star(rizki_win[2].get_center())
        star_eye_r = make_star(rizki_win[3].get_center())
        rizki_win[2].become(star_eye_l)
        rizki_win[3].become(star_eye_r)
        # Big smile
        smile = VMobject()
        smile.set_points_smoothly([
            [-0.25, -0.25, 0], [0, -0.1, 0], [0.25, -0.25, 0]
        ])
        smile.set_stroke("#EF4444", 5)
        rizki_win[4].become(smile)
        
        # Confetti burst
        confetti = VGroup()
        for _ in range(30):
            c = Square(side_length=np.random.uniform(0.08, 0.18), fill_color=np.random.choice(CONFETTI_COLORS), fill_opacity=1, stroke_width=0)
            c.move_to(rizki_win.get_center() + np.array([np.random.uniform(-2, 2), np.random.uniform(-1, 2), 0]))
            confetti.add(c)
        
        # Trophy
        trophy = VGroup(
            # Cup
            Polygon(
                [-0.3, 0, 0], [0.3, 0, 0], [0.25, 1.0, 0], [-0.25, 1.0, 0],
                fill_color=TROPHY_GOLD, fill_opacity=1, stroke_width=0
            ),
            # Handles
            Arc(radius=0.35, start_angle=PI*0.3, angle=PI*0.4, stroke_width=6, color=TROPHY_GOLD).shift(LEFT*0.3 + UP*0.3),
            Arc(radius=0.35, start_angle=PI*1.3, angle=-PI*0.4, stroke_width=6, color=TROPHY_GOLD).shift(RIGHT*0.3 + UP*0.3),
            # Base
            RoundedRectangle(width=0.8, height=0.2, corner_radius=0.05, fill_color=TROPHY_GOLD, fill_opacity=1, stroke_width=0).shift(DOWN*0.1),
            RoundedRectangle(width=1.0, height=0.15, corner_radius=0.03, fill_color="#F59E0B", fill_opacity=1, stroke_width=0).shift(DOWN*0.25),
        )
        trophy.move_to(rizki_win.get_center() + RIGHT*1.8 + UP*0.5)
        
        trophy_text = Text("JUARA\nTIDUR", font_size=28, weight=BOLD, color="#92400E", line_spacing=0.9).next_to(trophy, DOWN, buff=0.15)
        
        # Confetti animation
        self.play(FadeIn(rizki_win, scale=1.2), run_time=0.8)
        self.play(
            LaggedStart(*[
                AnimationGroup(
                    c.animate.shift(UP*np.random.uniform(1, 3) + RIGHT*np.random.uniform(-1, 1)).set_opacity(0),
                    run_time=np.random.uniform(1.5, 2.5),
                    rate_func=there_and_back
                ) for c in confetti
            ], lag_ratio=0.02),
            FadeIn(trophy, shift=UP*0.3),
            FadeIn(trophy_text),
            run_time=2.5
        )
        
        # Final text
        final_text = Text("Menang kecil? Besok off,\njadi bisa tidur lagi. 😴", font_size=42, color="#374151", line_spacing=1.1)
        final_text.next_to(rizki_win, DOWN, buff=1.0)
        self.play(Write(final_text), run_time=1)
        self.wait(2)
        
        # Fade out
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1)

if __name__ == "__main__":
    scene = RizkiTown()
    scene.render()