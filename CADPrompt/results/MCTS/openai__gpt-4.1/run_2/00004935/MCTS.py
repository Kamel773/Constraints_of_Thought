import cadquery as cq

# Step 1: Sketch and extrude the larger base cylinder
base_diameter = 1.5
base_height = 0.114796
base = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# Step 2: Sketch and extrude the smaller top cylinder on the top face of the base
small_diameter = 1.17857
small_height = 0.306123
top_cylinder = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .circle(small_diameter / 2)
    .extrude(small_height)
)

# Step 3: Combine the two cylinders
result = base.union(top_cylinder)

# Export as STL
result.val().exportStl("MCTS.stl")