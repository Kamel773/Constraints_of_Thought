import cadquery as cq

base_len = 1.49593
top_len = 0.910569
trap_height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754

half_base = base_len / 2
half_top = top_len / 2
half_height = trap_height / 2

bl = (-half_base + x_shift, -half_height)
br = (half_base + x_shift, -half_height)
tr = (half_top + x_shift, half_height)
tl = (-half_top + x_shift, half_height)

trap = (
    cq.Workplane("XY")
    .polyline([bl, br, tr, tl])
    .close()
)

prism = trap.extrude(extrude_width, both=True)

prism.val().exportStl("MCTS_with_CoT.stl")