import cadquery as cq

# Step 1: Sketch and extrude the base (larger) cylinder
base_diameter = 1.5
base_height = 0.114796

top_diameter = 1.17857
top_height = 0.306123

# Create the larger base cylinder
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# Step 3: Sketch and extrude the smaller top cylinder on top of the base
result = (
    result
    .faces("+Z")
    .workplane()
    .circle(top_diameter / 2)
    .extrude(top_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")