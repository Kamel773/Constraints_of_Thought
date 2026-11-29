import cadquery as cq

# Parameters
length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038

# Step 1: Create 2D rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Extrude to height
result = result.extrude(height)

# Step 3: Fillet all vertical edges (after extrusion)
result = result.edges().fillet(fillet_radius)

# Export as STL
result.val().exportStl("Const.stl")