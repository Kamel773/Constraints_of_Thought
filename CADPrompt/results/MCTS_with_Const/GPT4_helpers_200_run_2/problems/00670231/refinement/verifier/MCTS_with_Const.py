import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_dia = 0.45
offset_left = 0.075
# Create the base box centered at (0,0,0)
result = cq.Workplane("XY").box(length, width, height)
# The center of the left side along X is at -length/2; center is at 0; so offset towards left is in negative X
hole_x = -offset_left
hole_y = 0.0
# Cut the hole through the box from the top face, using the center of the bound box
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").center(hole_x, hole_y).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")
