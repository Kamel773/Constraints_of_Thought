import cadquery as cq

# Dimensions
length = 0.75      # X direction
width = 0.5       # Y direction
height = 0.375    # Z direction
semi_diameter = 0.5357
semi_radius = semi_diameter / 2

# Step 1: Create the rectangular base
rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Create the semi-circular cutout sketch on one of the longer faces
# We'll choose the face at X = length/2 (the +X face)
# The semi-circle will be centered vertically on the face, with its flat edge flush with the rectangle's surface

# Calculate the vertical (Y) center on the face
center_y = 0
# The semi-circle is to be placed so its flat side is aligned with the +X face, so its center is at (length/2, 0)

# Step 3: Cut the semi-circle
cutout = (
    rect
    .faces("+X")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, center_y)
    .moveTo(0, 0)
    .radiusArc((0, semi_radius), semi_radius)
    .lineTo(0, -semi_radius)
    .close()
    .cutBlind(-length)  # Cut through the entire part
)

# Export the final shape
cutout.val().exportStl("CoT_RS.stl")
