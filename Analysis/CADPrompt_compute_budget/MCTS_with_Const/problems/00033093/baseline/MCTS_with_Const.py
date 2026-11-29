import cadquery as cq
# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5
# Hole parameters
dia = 0.072899
# Hole positions
left_edge_dist = 0.252909
right_edge_dist = 0.127776
top_edge_dist = 0.595655
# Compute XY center of plate
x0 = -length/2
x1 = length/2
y0 = -width/2
y1 = width/2
# Y position for both holes (measured from top, so from y1)
hole_y = y1 - top_edge_dist
# X positions
left_hole_x = x0 + left_edge_dist
right_hole_x = x1 - right_edge_dist
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    .faces("+Z")
    .workplane()
    .pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)])
    .hole(dia, height)
)
result.val().exportStl("MCTS_with_Const.stl")