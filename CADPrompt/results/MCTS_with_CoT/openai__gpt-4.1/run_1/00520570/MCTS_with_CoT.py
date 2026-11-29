import cadquery as cq

base_width = 0.767871
top_width = 1.04978
height = 0.576632
length = 0.012814

half_base = base_width / 2
half_top = top_width / 2
half_height = height / 2

p1 = (-half_base, -half_height)
p2 = (half_base, -half_height)
p3 = (half_top, half_height)
p4 = (-half_top, half_height)

trapezoid = (
    cq.Workplane("XY")
      .polyline([p1, p2, p3, p4])
      .close()
)

solid = trapezoid.extrude(length, both=True)

solid.val().exportStl("MCTS_with_CoT.stl")