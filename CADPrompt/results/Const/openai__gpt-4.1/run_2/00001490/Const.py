import cadquery as cq

# Parameters
cylinder_height = 0.48649
cylinder_radius = 0.75
hole_diameter = 0.243243243243244
hole_depth = cylinder_height  # Through the entire cylinder

# Step 1: Create the main solid cylinder
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 2: Create the central circular cutout (hole)
hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(hole_diameter / 2)
    .extrude(hole_depth)
)

# Step 3: Subtract the hole from the main cylinder
final_object = cylinder.cut(hole)

# Export the final object as STL
final_object.val().exportStl("Const.stl")