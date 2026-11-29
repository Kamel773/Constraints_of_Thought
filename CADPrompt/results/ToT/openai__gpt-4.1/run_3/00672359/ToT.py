import cadquery as cq

# Define dimensions
square_side = 0.32592
extrude_height = 0.023387

# Start a workplane
wp = cq.Workplane("XY")

# Draw the square
square = wp.rect(square_side, square_side)

# Define triangle points
# Place the square with its lower-left corner at (0,0)
# Triangle's right angle will be at the top-left of the square
triangle_pts = [
    (0, square_side),  # top-left corner of square
    (0, square_side + square_side),  # move up by square_side
    (square_side, square_side)  # top-right corner of square
]

# Add the triangle to the sketch
shape = square.polyline(triangle_pts).close()

# Extrude the combined profile
result = shape.extrude(extrude_height)

# Export to STL
result.val().exportStl("ToT.stl")