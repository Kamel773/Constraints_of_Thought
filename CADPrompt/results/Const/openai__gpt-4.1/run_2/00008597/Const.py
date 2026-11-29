import cadquery as cq

# Parameters
length = 1.5
width = 1.5
height = 0.75

# Step 1: Define a square profile for the base shape
square_profile = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Extrude the square profile to the specified height
solid = square_profile.extrude(height)

# Export the result as STL
solid.val().exportStl("Const.stl")