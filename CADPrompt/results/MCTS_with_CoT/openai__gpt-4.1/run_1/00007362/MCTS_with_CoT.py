import cadquery as cq

# Parameters
length = 0.75
width = 0.06429
height = 0.03929

# Step 1: Create a centered rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Step 2: Verify center alignment
center = result.val().Center()
assert abs(center.x) < 1e-6 and abs(center.y) < 1e-6 and abs(center.z) < 1e-6, "Prism is not centered at origin"

# Step 3: Verify dimensions
bb = result.val().BoundingBox()
actual_length = bb.xmax - bb.xmin
actual_width = bb.ymax - bb.ymin
actual_height = bb.zmax - bb.zmin
assert abs(actual_length - length) < 1e-6, f"Length mismatch: {actual_length} vs {length}"
assert abs(actual_width - width) < 1e-6, f"Width mismatch: {actual_width} vs {width}"
assert abs(actual_height - height) < 1e-6, f"Height mismatch: {actual_height} vs {height}"

result.val().exportStl("MCTS_with_CoT.stl")