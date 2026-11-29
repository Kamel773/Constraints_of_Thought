import cadquery as cq

# Parameters
base_length = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate coordinates of the triangle
# Place base centered at y=0, x from -base_length/2 to +base_length/2
tip_x = 0
base_y = 0
tip_y = height
base_left = (-base_length/2, base_y)
base_right = (base_length/2, base_y)
tip = (tip_x, tip_y)

# Sketch triangle on XY, base on XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([base_left, base_right, tip])
    .close()
    .extrude(extrude_depth)
)

# Export as STL
triangle.val().exportStl("MCTS.stl")