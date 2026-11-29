import cadquery as cq
# Step 1: Create a 2D rectangle with dimensions 0.75 (length) x 0.5 (width)
length = 0.75
width = 0.5
height = 0.375
semi_diam = 0.5357
semi_rad = semi_diam / 2
# Create base rectangle and extrude
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Step 2: Select the front (long) face for the semi-circular cutout
# The face at Y = +width/2 (front face)
face_y = width / 2
# Step 3: On the front face, sketch a semi-circle with flat edge flush to the face
# The center of the semi-circle should be at (0, face_y, height/2), with the semi-circle extending into the block
# We will create the semi-circle by moving to the correct face and sketching on it
semi_center_z = height / 2
result = result.faces("<Y").workplane(centerOption="CenterOfMass").center(0, semi_center_z - height/2).moveTo(0, semi_rad).radiusArc((semi_rad, 0), -semi_rad).lineTo(-semi_rad, 0).close().cutBlind(-length)
# Step 4: Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")