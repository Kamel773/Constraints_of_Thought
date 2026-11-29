import cadquery as cq

# Parameters
length = 0.74999
width = 0.73843
corner_radius = 0.038
height = 0.11078
fillet_radius = 0.038

# Step 1 & 2: Create a rectangle with rounded corners (rounded square profile)
# Use workplane.centered().rect().extrude() and fillet after extrusion, since fillet requires a solid
solid = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .edges().fillet(corner_radius)  # Fillet all edges, or specify selection as needed
)

# Step 4: Optionally fillet vertical edges only with a different radius
solid = solid.edges("|Z").fillet(fillet_radius)

# Export the result as STL
solid.val().exportStl("Const.stl")