import cadquery as cq
# The code below matches the original request exactly.
# The triangle has base 0.20312 (along X), height 0.20312 (along Y), right angle at (0,0).
# It is then extruded along Z by 0.75 and rotated -90 degrees around Y.
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (0.20312, 0), (0, 0.20312), (0, 0)])
    .close()
)
solid = triangle.extrude(0.75)
# Rotate by -90 deg about Y axis, passing through origin (0,0,0)
result = solid.rotate((0,0,0), (0,1,0), -90)
result.val().exportStl("MCTS_with_Const.stl")
