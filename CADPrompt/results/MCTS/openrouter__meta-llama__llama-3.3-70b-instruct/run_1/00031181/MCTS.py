from cadquery import cq

# Create a base sketch of a rectangle with length 0.61135 meters and width 0.36026 meters centered at the origin.
result = cq.Workplane("XY").rect(0.61135, 0.36026).extrude(0.33843)

# The resulting rectangular prism is already centered at the origin and properly aligned with the coordinate axes.
# Therefore, no additional positioning or alignment steps are necessary.

# Export the result as an STL file
result.val().exportStl("MCTS.stl")