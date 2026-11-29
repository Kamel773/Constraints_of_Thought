import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

# Step 1: Create the rectangular prism
result = cq.Workplane('XY').box(length, width, height)

# Step 2: Create the semi-circle profile on the center of one long face (the XZ face at Y = width/2)
# The flat edge of the semicircle is aligned with the center of the long face (Y = width/2),
# and the center of the semicircle arc is placed so the semicircle cuts into the prism.

# The face at Y = width/2 is the positive Y face
face_y = width / 2

# The center of the flat edge of the semicircle is at (0, face_y, 0)
# The 2D semi-circle will be drawn in the XZ plane, and then extruded through -width to cut

semi_center_x = 0
semi_center_z = 0

semi_profile = (
    cq.Workplane('XZ', origin=(0, face_y, 0))
    .center(0, 0)
    .moveTo(-semi_radius, 0)
    .threePointArc((0, semi_radius), (semi_radius, 0))
    .lineTo(-semi_radius, 0)
    .close()
)

# Step 3: Cut the semi-circle shape through the entire width of the prism
result = result.cut(semi_profile.extrude(-width))

result.val().exportStl("MCTS_with_CoT.stl")