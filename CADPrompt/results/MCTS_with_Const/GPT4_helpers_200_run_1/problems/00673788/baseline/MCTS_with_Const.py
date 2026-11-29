import cadquery as cq

# Dimensions
square_size = 1.5
extrude_height = 0.09375
triangle_base = 1.125  # along X (bottom edge)
triangle_height = 1.3125  # along Y (right edge)

# Create the base square and extrude
result = cq.Workplane("XY").rect(square_size, square_size).extrude(extrude_height)

# Triangle vertices (projected on XY plane)
# Square bottom-left at (0,0), bottom-right at (1.5,0), top-right at (1.5,1.5), top-left at (0,1.5)
triangle_pts = [
    (square_size, 0),  # bottom-right (right angle)
    (square_size - triangle_base, 0),  # move left along bottom
    (square_size, triangle_height)  # move up along right edge
]

# Cut the triangle from the bottom-right corner
triangle_cut = (
    cq.Workplane("XY")
      .polyline(triangle_pts)
      .close()
      .extrude(extrude_height + 0.01)  # ensure full cut through
)

result = result.cut(triangle_cut)

# Export the final model as STL
result.val().exportStl("MCTS_with_Const.stl")