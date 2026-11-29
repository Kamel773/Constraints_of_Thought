import cadquery as cq
# Draw a right triangle in the ZX plane with base=0.75, height=0.75
triangle_pts = [
    (0, 0),           # origin (right angle)
    (0.75, 0),        # base along Z
    (0, 0.75),        # height along X
    (0, 0)            # close the triangle
]
# Start a workplane in the ZX plane (origin at (0,0,0) in XZ)
wp = cq.Workplane("ZX").polyline(triangle_pts).close()
# Extrude in Y direction by 0.03 units, centered along Y-axis
result = wp.extrude(0.03, both=True)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")