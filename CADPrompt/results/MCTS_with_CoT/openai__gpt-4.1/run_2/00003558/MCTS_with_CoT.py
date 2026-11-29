import cadquery as cq

# Step 1: Create a 2D rectangle on the XY plane
length = 0.59437
width = 0.44577
height = 0.37148
result = cq.Workplane('XY').rect(length, width)

# Step 2: Extrude the rectangle upward to form the prism
result = result.extrude(height)

# Step 3: Verify the solid dimensions
bbox = result.val().BoundingBox()
assert abs(bbox.xlen - length) < 1e-5, f'Length mismatch: {bbox.xlen} vs {length}'
assert abs(bbox.ylen - width) < 1e-5, f'Width mismatch: {bbox.ylen} vs {width}'
assert abs(bbox.zlen - height) < 1e-5, f'Height mismatch: {bbox.zlen} vs {height}'

# Export the result as STL
result.val().exportStl("MCTS_with_CoT.stl")