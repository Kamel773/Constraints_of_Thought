import cadquery as cq

# Dimensions
cyl1_diameter = 0.38527
cyl1_height = 0.256849
cyl2_diameter = 0.256849
cyl2_height = 0.493151

# Create the first cylinder (base)
base_cyl = cq.Workplane("XY").circle(cyl1_diameter / 2).extrude(cyl1_height)

# Create the second cylinder, positioned so its base is centered on the base of the first cylinder
# Since we want the second cylinder attached to the base of the first, we position it below the first cylinder
cyl2 = (
    cq.Workplane("XY")
    .circle(cyl2_diameter / 2)
    .extrude(-cyl2_height)
)

# Combine the two cylinders
result = base_cyl.union(cyl2)

# Export to STL
result.val().exportStl("MCTS.stl")