import cadquery as cq

# Step 1: Create a base circle sketch for the main cylinder
base_diameter = 0.567213
base_radius = base_diameter / 2.0
main_height = 0.5625

tier_diameter = 0.266022
tier_radius = tier_diameter / 2.0
tier_height = 0.1875

# Create main cylinder
main_cylinder = (
    cq.Workplane("XY")
    .circle(base_radius)
    .extrude(main_height)
)

# Step 3: On the top face, sketch a secondary centered circle for the upper tier
# Select the top face
top_face = main_cylinder.faces("+Z")

# Draw the second circle and extrude
final_obj = (
    top_face
    .workplane(centerOption="CenterOfBoundBox")
    .circle(tier_radius)
    .extrude(tier_height)
)

# Export the solid as STL
final_obj.val().exportStl("Const.stl")