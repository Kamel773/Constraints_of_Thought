import cadquery as cq

# Define dimensions
length = 1.5
width = 1.5
height = 0.75

# Step 1: Create a square profile for the base shape
square_profile = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Extrude the square profile to form a 3D solid
solid = square_profile.extrude(height)

# Export the solid to STL
solid.val().exportStl("Const.stl")