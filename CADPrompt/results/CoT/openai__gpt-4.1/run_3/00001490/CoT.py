import cadquery as cq

# Step 1: Create the main cylinder
height = 0.48649
outer_radius = 0.75
main_cyl = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Step 2: Create the central cutout cylinder
diameter_cutout = 0.243243243243244
radius_cutout = diameter_cutout / 2
cutout_cyl = cq.Workplane("XY").circle(radius_cutout).extrude(height)

# Step 3: Subtract the cutout from the main cylinder
result = main_cyl.cut(cutout_cyl)

# Step 4: Export the result as STL
result.val().exportStl("CoT.stl")
