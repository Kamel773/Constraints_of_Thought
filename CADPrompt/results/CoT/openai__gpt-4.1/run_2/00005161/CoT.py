import cadquery as cq

# Dimensions
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151

# Create the first (base) cylinder
base_cyl = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Create the second cylinder and position it on top of the base's bottom face
second_cyl = (
    cq.Workplane("XY")
    .circle(second_diameter/2)
    .extrude(second_height)
)

# Combine the two cylinders: attach the second one to the center of the base's bottom face
# The second cylinder's base should coincide with Z=0 (same as base), so we can just add them
result = base_cyl.union(second_cyl)

# Export to STL
result.val().exportStl("CoT.stl")
