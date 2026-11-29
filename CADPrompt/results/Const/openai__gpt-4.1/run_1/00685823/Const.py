import cadquery as cq

# Step 1: Define dimensions
length = 0.668421  # Length of the square block (x-direction)
width = 0.334211   # Width of the square block (y-direction)
cutout_diameter = 0.2625  # Diameter of circular cutout
extrude_height = length    # As per spec, extrude to length

# Step 2: Create 2D base and subtract circle cutout at top-right corner
# Note: rectangle starts at (0, 0) since centered=False
solid = (
    cq.Workplane("XY")
    .rect(length, width, centered=False)
    .extrude(extrude_height)  # Extrude first to make a solid
    .faces('>Z')              # Select the top face
    .workplane()              # New workplane on top face
    .center(length, width)    # Move to top-right corner
    .circle(cutout_diameter / 2)
    .cutThruAll()             # Cut cylinder through all
)

# Save as STL
solid.val().exportStl("Const.stl")