import cadquery as cq

# Step 1: Define dimensions for the main plate
length = 0.231564
width = 0.028954
height = 0.926255

# Step 2: Define dimensions for the rectangular hole
hole_length = 0.12897
hole_height = 0.479215
vertical_gap = 0.005463

# Step 3: Calculate the position of the hole
# The hole is centered horizontally, and offset vertically from the bottom
plate_center_x = 0
plate_center_y = 0
# The plate is created in the XY plane, centered at (0,0)
hole_center_x = 0  # horizontally centered
# The bottom of the hole is at: bottom_of_plate + vertical_gap
# So hole_center_y = -height/2 + vertical_gap + hole_height/2
hole_center_y = -height/2 + vertical_gap + hole_height/2

# Step 4: Create the main plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 5: Cut the rectangular hole
# We'll sketch the rectangle on the top face, then cut through
# The error was the selector: faces(">") is not valid. Should be faces(">Z") for top face.
result = (
    plate
    .faces(">Z")  # Select the top (+Z) face for the cut
    .workplane(centerOption='CenterOfMass')
    .center(hole_center_x, hole_center_y)
    .rect(hole_length, hole_height)
    .cutBlind(-width*2)
)

# Step 6: Translate the part
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export to STL
result.val().exportStl("Const.stl")