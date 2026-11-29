import cadquery as cq

# Step 1: Define a circle profile with radius 0.75 units
radius = 0.75
circle_profile = cq.Workplane("XY").circle(radius)

# Step 2: Extrude the circle along Z by 0.20923 units
height = 0.20923
solid = circle_profile.extrude(height)

# Export the solid to STL
solid.val().exportStl("Const.stl")