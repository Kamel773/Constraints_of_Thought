import cadquery as cq

# Step 1: Sketch a circle with diameter 0.567213 units on the XY plane
base_diameter = 0.567213
base_height = 0.5625

top_diameter = 0.266022
top_height = 0.1875

# Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# On the top face, sketch and extrude the smaller cylinder
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(top_diameter / 2)
    .extrude(top_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")