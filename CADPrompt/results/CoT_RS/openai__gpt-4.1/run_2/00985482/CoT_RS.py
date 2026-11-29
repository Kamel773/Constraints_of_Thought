import cadquery as cq

# Dimensions for the outer trapezoid
length = 0.75  # along X
width = 0.340821  # along Y
height = 0.031444  # extrusion height
left_margin = 0.117823  # on left side of length
right_margin = 0.16366  # on right side of length

# Calculate X-coordinates for the base and top of the trapezoid
x0 = 0  # starting X
x1 = length  # ending X
x0_top = x0 + left_margin  # left margin for the shorter top
x1_top = x1 - right_margin  # right margin for the shorter top

# Y-coordinates
y0 = 0  # bottom
y1 = width  # top

# Create outer trapezoid points (clockwise)
outer_pts = [
    (x0, y0),            # bottom left
    (x1, y0),            # bottom right
    (x1_top, y1),        # top right
    (x0_top, y1)         # top left
]

# Offset for the inner (hole) trapezoid
offset = 0.047166

# Inner trapezoid base and top shrink by offset
x0_in = x0 + offset
x1_in = x1 - offset
x0_top_in = x0_top + offset
x1_top_in = x1_top - offset
y0_in = y0 + offset
y1_in = y1 - offset

# Create inner trapezoid points (clockwise)
inner_pts = [
    (x0_in, y0_in),
    (x1_in, y0_in),
    (x1_top_in, y1_in),
    (x0_top_in, y1_in)
]

# Start modeling
result = (
    cq.Workplane("XY")
      .polyline(outer_pts)
      .close()
      .extrude(height)
      .faces('>Z').workplane()
      .polyline(inner_pts)
      .close()
      .cutThruAll()
)

# Export to STL
result.val().exportStl("CoT_RS.stl")