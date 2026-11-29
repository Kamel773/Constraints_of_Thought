import cadquery as cq

# Parameters
cylinder_diameter = 1.5
cylinder_radius = cylinder_diameter / 2
cylinder_height = 0.440903

# Step 1: Create a cylinder primitive
cyl = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 2: Align the cylinder axis with the X-axis by rotating 90 deg about Y
cyl_oriented = cyl.rotate((0,0,0), (0,1,0), 90)

# Export
cyl_oriented.val().exportStl("Const.stl")