import cadquery as cq

# Step 1: Create the main cylinder
height = 0.48649
outer_radius = 0.75
main_cylinder = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Step 2: Create the central cutout (hole)
hole_diameter = 0.243243243243244
main_cylinder = main_cylinder.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)

# Step 3: Export the final object as STL
main_cylinder.val().exportStl("CoT_RS.stl")
