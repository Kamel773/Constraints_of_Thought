import cadquery as cq

# Step 1: Define dimensions for the square
length = 0.02812
width = 0.02812

# Step 2: Create a 2D square profile centered at the origin
square_profile = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
)

# Step 3: Extrude the 2D profile to a height of 0.75 units
extrusion_height = 0.75
solid = square_profile.extrude(extrusion_height)

# Export the solid as STL
solid.val().exportStl("Const.stl")