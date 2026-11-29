import cadquery as cq
# Draw a right triangle in the ZX plane with base 0.75 (Z) and height 0.75 (X)
triangle_points = [
    (0, 0),        # right angle corner
    (0.75, 0),    # base along Z axis
    (0, 0.75)     # height along X axis
]
# Workplane origin is at (0,0,0), plane is XZ, Y is normal
wp = cq.Workplane("XZ").polyline(triangle_points).close()
# Extrude in positive Y direction by 0.03 units
prism = wp.extrude(0.03)
# Center along Y axis (extrusion is from Y=0 to Y=0.03, so shift by -0.015)
result = prism.translate((0, -0.015, 0))
result.val().exportStl("MCTS_with_Const.stl")