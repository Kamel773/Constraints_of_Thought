import cadquery as cq
length = 1.16102
width = 0.0729
height = 1.5
hole_dia = 0.072899
left_hole_offset = 0.252909
right_hole_offset = 0.127776
top_offset = 0.595655
# Calculate x positions relative to center
x_left = -length/2 + left_hole_offset
x_right = length/2 - right_hole_offset
# Calculate y position relative to center (top is +width/2)
y_hole = width/2 - top_offset
# Start with solid plate
result = cq.Workplane('XY').box(length, width, height)
# The holes must go through the thickness (height) of the plate, so drill from top face
result = result.faces('>Z').workplane(origin=(0,0,0))\
    .pushPoints([(x_left, y_hole), (x_right, y_hole)])\
    .hole(hole_dia, height)
result.val().exportStl("MCTS_with_Const.stl")
