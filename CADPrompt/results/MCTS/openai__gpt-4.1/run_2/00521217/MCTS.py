import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.059646 units on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.059646 / 2)
    .extrude(0.750036)
)

# Step 3: Sketch a circle with a diameter of 0.029823 units on the bottom face of the first cylinder
# Step 2: Extrude this circle downward by 3.75018 units (5 * 0.750036)
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(0.029823 / 2)
    .extrude(-3.75018)
)

# Export as STL
result.val().exportStl("MCTS.stl")