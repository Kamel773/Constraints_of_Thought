import cadquery as cq

horizontal_len = 0.024896
vertical_spline_len = 0.752339
extrude_depth = 0.018672
l_thickness = 0.05

sk = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(horizontal_len, 0)
    .spline([
        (horizontal_len + 0.025, vertical_spline_len * 0.4),
        (horizontal_len + 0.02, vertical_spline_len)
    ], includeCurrent=True)
    .lineTo(horizontal_len + 0.02, vertical_spline_len + 0.1)
    .lineTo(horizontal_len + 0.02 - l_thickness, vertical_spline_len + 0.1)
    .lineTo(horizontal_len - l_thickness, vertical_spline_len)
    .spline([
        (horizontal_len - l_thickness - 0.025, vertical_spline_len * 0.4),
        (0, 0)
    ], includeCurrent=True)
    .close()
)
solid = sk.extrude(extrude_depth)
solid.val().exportStl("MCTS_with_CoT.stl")