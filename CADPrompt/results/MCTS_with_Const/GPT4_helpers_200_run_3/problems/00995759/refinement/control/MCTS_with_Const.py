import cadquery as cq
# Dimensions
length = 0.75
width = 0.5
height = 0.375
semi_diam = 0.5357
semi_rad = semi_diam / 2

# Step 1: Create the base rectangle and extrude
result = cq.Workplane('XY').rect(length, width).extrude(height)

# Step 2: On the front long face (Y = +width/2), sketch a semi-circle with its flat edge flush to the rectangle's face
# The center of the semi-circle is at (0, width/2, semi_rad) relative to the bottom of the block, and the arc cuts into the block

# Move to front face (Y positive), at the bottom edge, centered along X
# The workplane is offset up by semi_rad so the flat edge is flush to the face
wp = result.faces('>Y').workplane(origin=(0, width/2, semi_rad))
# Draw the semi-circle: flat edge on Y=+width/2, arc cuts into block along -Y
wp = wp.moveTo(-semi_rad, 0).threePointArc((0, semi_rad), (semi_rad, 0)).lineTo(-semi_rad, 0).close()
# Cut through the thickness of the block
result = wp.cutBlind(-height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
