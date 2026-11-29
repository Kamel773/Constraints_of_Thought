import cadquery as cq

# Parameters
length = 0.74999
width = 0.73843
extrude_height = 0.11078
corner_radius = 0.05  # Slightly less than half the smallest dimension to ensure proper rounding
fillet_radius = 0.038

# Step 1 & 2: Create a rounded rectangle (rounded square)
# Use the center workplane, then rect, then fillet on the resulting solid
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Step 3: Fillet all box edges (side edges only, exclude top/bottom faces)
# Select all vertical edges (along Z)
solid = base.edges("|Z").fillet(fillet_radius)
# Optionally, fillet the corner edges at the base before extrusion with a different method.

# Step 4: Fillet horizontal edges at base for corner rounding (optional, alternate approach)
# solid = solid.edges("<Z").fillet(corner_radius)  # Uncomment if you want to fillet base as well

# Export as STL
solid.val().exportStl("Const.stl")