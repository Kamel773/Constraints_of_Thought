import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
offset_left = 0.075
# Step 1: Create the rectangle on the XY-plane
wp = cq.Workplane('XY').rect(length, width)
# Step 2: Extrude the rectangle to the specified height
solid = wp.extrude(height)
# Step 3: Position and cut the hole
hole_center_x = (length / 2) - offset_left
hole_center_y = width / 2
result = solid.faces('>Z').workplane().center(hole_center_x, hole_center_y).hole(hole_diameter)
result.val().exportStl("MCTS_with_CoT.stl")