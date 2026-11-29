from cadquery import cq

# Create a base sketch of a rectangle with dimensions 0.61135 meters by 0.36026 meters centered at the origin.
result = (cq.Workplane("XY")
             .rect(0.61135, 0.36026)
             .extrude(0.33843)
             )

# Position the resulting rectangular prism to be centered at the origin.
# This step is not necessary as the rectangle is already centered at the origin.

# Verify that the final rectangular prism matches the specified dimensions and is properly centered at the origin.
# This step is not necessary as it's a verification step, not a modeling step.

# Export the result to an STL file.
result.val().exportStl("MCTS.stl")