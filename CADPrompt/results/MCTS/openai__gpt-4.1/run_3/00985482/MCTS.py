import cadquery as cq

# Dimensions of the outer trapezoid
length = 0.75  # base length (bottom)
top_width = 0.340821  # top width
height = 0.031444  # extrusion height
left_margin = 0.117823
right_margin = 0.16366

# Coordinates for the outer trapezoid (2D sketch)
# Place the base on y=0, center at x=0
# Bottom vertices
x0 = -length / 2  # left bottom
x1 = length / 2   # right bottom
y0 = 0
# Top vertices (offset inwards by left_margin and right_margin)
x2 = x0 + left_margin   # left top
x3 = x1 - right_margin  # right top
y1 = top_width          # height in Y of the top edge

outer_trapezoid_pts = [
    (x0, y0),        # left bottom
    (x1, y0),        # right bottom
    (x3, y1),        # right top
    (x2, y1)         # left top
]

# Offsets for the inner trapezoid (hole)
offset = 0.047166

# For the inner trapezoid, offset each edge inward by 'offset'
# Bottom edge
ix0 = x0 + offset          # left bottom (inward)
ix1 = x1 - offset          # right bottom (inward)
# Top edge
ix2 = x2 + offset          # left top (inward)
ix3 = x3 - offset          # right top (inward)
# Y positions
iy0 = y0 + offset               # bottom in Y
# The inner top width is less than the outer's, so y1 stays same, but the inner top edge is shifted downward by offset
iy1 = y1 - offset

inner_trapezoid_pts = [
    (ix0, iy0),        # left bottom
    (ix1, iy0),        # right bottom
    (ix3, iy1),        # right top
    (ix2, iy1)         # left top
]

# Create the outer trapezoid solid
result = (
    cq.Workplane("XY")
      .polyline(outer_trapezoid_pts)
      .close()
      .extrude(height)
)

# Create the inner trapezoidal hole and cut it out
result = (
    result.faces('>Z')
          .workplane()
          .polyline(inner_trapezoid_pts)
          .close()
          .cutBlind(-height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")