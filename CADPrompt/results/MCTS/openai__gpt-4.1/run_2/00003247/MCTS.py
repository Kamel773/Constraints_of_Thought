import cadquery as cq

# Step 1: Create a rectangle with a width of 0.7 units and a length of 0.3 units on the XY plane, centered at the origin
width = 0.7
length = 0.3
height = 0.3

result = (
    cq.Workplane("XY")
    .center(0, 0)  # Explicitly center on origin
    .rect(width, length, centered=True)
    .extrude(height)
)

# Step 4: Confirm the dimensions (optional, for debugging)
# bbox = result.val().BoundingBox()
# print(f"X: {bbox.xlen}, Y: {bbox.ylen}, Z: {bbox.zlen}")

# Export the result as STL
result.val().exportStl("MCTS.stl")