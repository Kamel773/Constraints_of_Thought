import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
offset_left = 0.075
# Create the rectangular solid
result = cq.Workplane("XY").box(length, width, height)
# Position for the hole: center shifted left by offset_left along X
hole_center_x = -offset_left
hole_center_y = 0
# Cut the circular hole through the solid
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").center(hole_center_x, hole_center_y).hole(hole_diameter)
# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")