import cadquery as cq

# Parameters
length = 1.5  # Length of the square
width = 1.5   # Width of the square
extrude_height = 0.75  # Height to extrude

# Step 1: Create a square base profile
square_profile = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Extrude the square profile upward to form a 3D solid
solid = square_profile.extrude(extrude_height)

# Export the solid to STL
solid.val().exportStl("Const.stl")