import cadquery as cq

# Dimensions for the outer trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823

# Outer trapezoid points (2D sketch)
# Bottom left at (0,0), bottom right at (length, 0)
# Top left: x = left_margin, y = width
# Top right: x = length - right_margin, y = width
outer_pts = [
    (0, 0),
    (length, 0),
    (length - right_margin, width),
    (left_margin, width)
]

# Offset for inner trapezoid
offset = 0.047166

# Inner trapezoid points
# Offset inwards from each edge
inner_bottom_left = (0 + offset, 0 + offset)
inner_bottom_right = (length - offset, 0 + offset)
inner_top_left = (left_margin + offset, width - offset)
inner_top_right = (length - right_margin - offset, width - offset)
inner_pts = [
    inner_bottom_left,
    inner_bottom_right,
    inner_top_right,
    inner_top_left
]

# Create the outer trapezoid and extrude
result = (
    cq.Workplane("XY")
      .polyline(outer_pts)
      .close()
      .extrude(height)
)

# Create the inner trapezoid and cut (hole)
result = (
    result.faces('>Z')
          .workplane()
          .polyline(inner_pts)
          .close()
          .cutBlind(-height)
)

# Export as STL
result.val().exportStl("ToT.stl")