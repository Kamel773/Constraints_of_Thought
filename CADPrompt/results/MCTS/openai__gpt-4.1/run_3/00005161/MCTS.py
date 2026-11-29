import cadquery as cq

# Dimensions
big_diameter = 0.38527
big_height = 0.256849
small_diameter = 0.256849
small_height = 0.493151

# Create the first (larger) cylinder
cyl1 = cq.Workplane("XY").circle(big_diameter / 2).extrude(big_height)

# Create the second (smaller, taller) cylinder, positioned so its base is flush with the base of the first cylinder and centered
cyl2 = (
    cq.Workplane("XY")
    .circle(small_diameter / 2)
    .extrude(small_height)
)

# Fuse the two cylinders together
result = cyl1.union(cyl2)

# Export as STL
result.val().exportStl("MCTS.stl")