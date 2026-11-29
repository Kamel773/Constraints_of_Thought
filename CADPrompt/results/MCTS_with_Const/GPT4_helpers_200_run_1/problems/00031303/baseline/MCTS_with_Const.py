import cadquery as cq

# Dimensions
rect_width = 0.75
rect_height = 0.75
semi_diam = 0.75
semi_rad = semi_diam / 2
extrude_height = 0.16071
cutout_diam = semi_diam / 4
cutout_rad = cutout_diam / 2

# Build the filled U-shaped profile
wp = cq.Workplane("XY")
# Start at bottom left of rectangle
start_x = -rect_width/2
start_y = 0
wp = wp.moveTo(start_x, start_y)
# Draw rectangle upwards
wp = wp.lineTo(start_x, rect_height)
wp = wp.lineTo(start_x + rect_width, rect_height)
wp = wp.lineTo(start_x + rect_width, start_y)
# Draw semi-circle from bottom right to bottom left (counterclockwise)
wp = wp.threePointArc((0, -semi_rad), (start_x, start_y))
# Close the profile
wp = wp.close()
# Extrude
result = wp.extrude(extrude_height)

# Make the circular cutout at the center of the semi-circle
cutout_center = (0, -semi_rad)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").center(*cutout_center).hole(cutout_diam, depth=extrude_height)

result.val().exportStl("MCTS_with_Const.stl")