import cadquery as cq

# Step 1: Create the main cylinder body
cylinder_radius = 0.75
cylinder_height = 0.48649
main_cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 2: Create the central hole (cutout)
hole_diameter = 0.243243243243244
hole_radius = hole_diameter / 2
hole_height = cylinder_height  # Hole passes through the entire cylinder
hole = cq.Workplane("XY").circle(hole_radius).extrude(hole_height)

# Step 3: Subtract the hole from the cylinder
donut = main_cylinder.cut(hole)

# Export the result as STL
donut.val().exportStl("Const.stl")