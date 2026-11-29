import cadquery as cq

# Parameters
enclosure_length = 0.9  # X direction
enclosure_width = 1.5   # Y direction
enclosure_height = 0.75 # Z direction
hole_diameter = 0.45
hole_offset = 0.075  # Offset from center towards negative X (left)

# Step 1: Create the rectangular box (extrude a rectangle)
box = (
    cq.Workplane("XY")
    .rect(enclosure_length, enclosure_width)
    .extrude(enclosure_height)
)

# Step 2: Cut the circular hole, offset towards the left side
# Center of rectangle is at (0, 0); left is negative X.
hole_x = -hole_offset
hole_y = 0

result = (
    box.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("CoT.stl")
