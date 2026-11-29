import cadquery as cq

# Dimensions
width = 0.333333
height = 0.083333
length = 0.666667  # 0.75 - height
thickness = 0.083333  # Choose bracket thickness same as height

# Create 2D sketch of L-shape
l_sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(width, 0)
    .lineTo(width, height)
    .lineTo(height, height)
    .lineTo(height, length)
    .lineTo(0, length)
    .close()
)

# Extrude the L-shape to bracket thickness
result = l_sketch.extrude(thickness)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")