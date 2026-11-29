import cadquery as cq

# Dimensions
large_dia = 0.059646
large_height = 0.750036
small_dia = 0.029823
small_height = 3.75018

# Create the large cylinder
large_cyl = cq.Workplane("XY").circle(large_dia / 2).extrude(large_height)

# Create the small, longer cylinder on the bottom face, concentric
small_cyl = (
    cq.Workplane("XY")
    .circle(small_dia / 2)
    .extrude(small_height)
    .translate((0, 0, -small_height))
)

# Union the two cylinders
result = large_cyl.union(small_cyl)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")