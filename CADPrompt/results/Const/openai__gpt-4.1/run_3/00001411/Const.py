import cadquery as cq

# Step 1: Define cylinder dimensions
height = 1.5
radius = 0.014425

# Step 2: Create the cylinder aligned along the Z axis with base on XY plane
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Export the solid to STL
cylinder.val().exportStl("Const.stl")