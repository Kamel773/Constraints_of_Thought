import cadquery as cq

# Parameters
square_side = 0.32592
extrude_height = 0.023387

# Points for the sketch
# Square lower-left at (0, 0)
sq_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side)
]

# Right triangle attached to the top edge of the square
# One right-angle vertex at (0, square_side)
# Next at (square_side, square_side)
# Third vertex at (0, square_side + square_side)
tri_pts = [
    (0, square_side),
    (square_side, square_side),
    (0, square_side + square_side)
]

# Create the sketch
sketch = (
    cq.Workplane("XY")
    .polyline(sq_pts).close()
    .polyline(tri_pts).close()
)

# Extrude
result = sketch.extrude(extrude_height)

# Export as STL
result.val().exportStl("ToT.stl")