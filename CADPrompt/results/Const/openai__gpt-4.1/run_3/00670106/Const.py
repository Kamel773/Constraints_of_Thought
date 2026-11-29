import cadquery as cq

# Step 1: Create a cylinder with radius 0.75 (diameter=1.5) and height 0.440903, default axis is Z
cylinder = cq.Workplane("XY").cylinder(0.440903, 0.75)

# Step 2: Rotate the cylinder to align its axis with the X-axis
# Rotate 90 degrees about Y so the axis goes from Z to X
grabbed = cylinder.rotate((0,0,0), (0,1,0), 90)

# Export the result as STL
grabbed.val().exportStl("Const.stl")