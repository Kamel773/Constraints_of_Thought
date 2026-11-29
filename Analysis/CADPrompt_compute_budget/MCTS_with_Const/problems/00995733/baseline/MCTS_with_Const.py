import cadquery as cq
# Dimensions
horizontal_len = 0.024896
vertical_curve_len = 0.752339
extrude_depth = 0.018672
thickness = 0.018  # Thickness of the L profile
curve_offset = 0.012  # How much the curve bows to the left
# Points for the L-shape outline (clockwise)
p0 = (0, 0)
p1 = (horizontal_len, 0)
p2 = (horizontal_len, thickness)
p3 = (horizontal_len, thickness + 0.03)  # vertical stem width
# Spline control points for curved vertical section
curve_start = (horizontal_len, thickness)
curve_mid = (horizontal_len - curve_offset, thickness + vertical_curve_len * 0.5)
curve_end = (horizontal_len - curve_offset, thickness + vertical_curve_len)
p4 = curve_end
# Top straight segment of vertical
p5 = (horizontal_len - curve_offset, thickness + vertical_curve_len + 0.08)
p6 = (horizontal_len - curve_offset - thickness, thickness + vertical_curve_len + 0.08)
p7 = (horizontal_len - curve_offset - thickness, thickness)
p8 = (0, thickness)
# Create sketch
sketch = (
    cq.Workplane("XY")
    .moveTo(*p0)
    .lineTo(*p1)
    .lineTo(*p2)
    .spline([curve_mid, curve_end])
    .lineTo(*p5)
    .lineTo(*p6)
    .lineTo(*p7)
    .lineTo(*p8)
    .close()
)
# Extrude the 2D profile
result = sketch.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")