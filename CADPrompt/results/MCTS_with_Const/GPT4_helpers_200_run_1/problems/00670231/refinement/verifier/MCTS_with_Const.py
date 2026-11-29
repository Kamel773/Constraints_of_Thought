import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
offset_left = 0.075
# Create the rectangular solid
result = cq.Workplane("XY").box(length, width, height)
# Position for the hole: offset from rectangle center towards negative X (left)
hole_center_x = -offset_left
hole_center_y = 0
# Cut the circular hole through the solid (extrude all the way through)
result = result.workplane(offset=height/2).center(hole_center_x, hole_center_y).hole(hole_diameter)
# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")