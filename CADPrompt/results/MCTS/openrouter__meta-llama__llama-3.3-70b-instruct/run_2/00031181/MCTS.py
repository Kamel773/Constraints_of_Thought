from cadquery import cq

# Create a base sketch centered at the origin with a length of 0.61135 meters and a width of 0.36026 meters.
result = cq.Workplane("XY").rect(0.61135, 0.36026)

# Extrude the base sketch to a height of 0.33843 meters to form the rectangular prism.
result = result.extrude(0.33843)

# The positioning is implicit in CadQuery as it uses the workplane's origin by default.
# Thus, no explicit positioning step is required after extrusion.

# Verify that the rectangular prism is properly constructed and centered at the origin as per the specified dimensions.
# This verification is more about checking the dimensions and visual inspection rather than an automated step in the code.
result.val().exportStl("MCTS.stl")