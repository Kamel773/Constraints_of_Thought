import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_dia = 0.45
offset_left = 0.075
# Create the base box
result = cq.Workplane("XY").box(length, width, height)
# Calculate the hole center: offset -0.075 units from center along the length (X axis)
hole_x = -offset_left
hole_y = 0.0
# Cut the hole through the box from the top face
top_face = result.faces(">Z")
result = top_face.workplane(centerOption="CenterOfBoundBox").center(hole_x, hole_y).hole(hole_dia)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")