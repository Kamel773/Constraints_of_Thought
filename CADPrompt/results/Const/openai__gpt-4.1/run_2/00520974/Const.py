import cadquery as cq

# Step 1: Create a 2D square profile
side_length = 0.25
square_profile = cq.Workplane("XY").rect(side_length, side_length)

# Step 2: Extrude the square profile along the Z axis
extrude_length = 0.5
solid = square_profile.extrude(extrude_length)

# Export the solid to STL
solid.val().exportStl("Const.stl")