import cadquery as cq

# Step 1: Create a square base to serve as the profile for extrusion
side_length = 0.25
square_profile = cq.Workplane("XY").rect(side_length, side_length)

# Step 2: Extrude the square profile to achieve the desired 3D shape
extrude_length = 0.5
solid = square_profile.extrude(extrude_length)

# Export the solid to STL
solid.val().exportStl("Const.stl")