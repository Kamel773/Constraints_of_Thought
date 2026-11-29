import cadquery as cq

# Step 1: Create the base rectangle
length = 0.75
width = 0.5
height = 0.375

rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Define the semi-circle cutout
semi_diameter = 0.5357
semi_radius = semi_diameter / 2.0

# The semi-circular cutout will be on one of the longer sides (length side),
# with the flat edge flush with the rectangle's side. Let's choose the positive X side.
# The center of the semi-circle will be positioned at (length/2, 0) on the XY plane.

cutout = (
    cq.Workplane("XY")
    .moveTo(length/2, 0)
    .lineTo(length/2, semi_radius)  # Move up to the start of the arc
    .radiusArc((length/2, -semi_radius), -semi_radius)  # Draw semi-circle
    .close()  # Close back to start
    .extrude(height + 0.01)  # Extrude slightly more than the object height
)

# Step 3: Cut the semi-circle from the main body
result = rect.cut(cutout)

# Step 4: Export as STL
result.val().exportStl("CoT_RS.stl")
