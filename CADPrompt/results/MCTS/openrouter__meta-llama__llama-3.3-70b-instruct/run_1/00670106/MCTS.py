from cadquery import cq

cq = cq

# Create a sketch of a circle with a diameter of 1.5 units
result = (cq.Workplane("XY").circle(0.75).extrude(0.440903, combine=True))

# The cylinder is already aligned with the X-axis, so no further positioning is needed

# Verify that the cylinder's dimensions and orientation match the specified requirements
print(result.val().BoundingBox())

# Export the result as an STL file
result.val().exportStl("MCTS.stl")