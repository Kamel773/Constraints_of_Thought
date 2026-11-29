import cadquery as cq

horiz_len = 0.024896
vert_total_len = 0.752339
extrude_depth = 0.018672
thickness = 0.03
curve_height = 0.15
curve_radius = 0.09

# Points defining the L shape with a curved vertical section
p0 = (0, 0)
p1 = (horiz_len, 0)
p2 = (horiz_len, curve_height * 0.4)
p3 = (horiz_len - curve_radius * 0.2, curve_height * 0.7)
p4 = (horiz_len - curve_radius * 0.6, curve_height)
p5 = (horiz_len - curve_radius, curve_height)
p6 = (horiz_len - curve_radius, vert_total_len)
p7 = (horiz_len - curve_radius - thickness, vert_total_len)
p8 = (horiz_len - curve_radius - thickness, curve_height)
p9 = (thickness, curve_height)
p10 = (thickness, 0)

result = (
    cq.Workplane("XY")
    .moveTo(*p0)
    .lineTo(*p1)
    .spline([p2, p3, p4, p5])
    .lineTo(*p6)
    .lineTo(*p7)
    .lineTo(*p8)
    .lineTo(*p9)
    .lineTo(*p10)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
