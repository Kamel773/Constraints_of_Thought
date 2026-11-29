import cadquery as cq

# Parameters
square_size = 1.5
height = 0.09375
triangle_base = 1.125      # along x (bottom edge)
triangle_height = 1.3125   # along y (right edge)

# Make the square
result = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(height)
)

# Create the triangle to cut from bottom-right corner
# The right angle is at (square_size/2, -square_size/2)
# Triangle points:
# 1. (square_size/2, -square_size/2)                # bottom-right corner
# 2. (square_size/2 - triangle_base, -square_size/2) # along bottom edge
# 3. (square_size/2, -square_size/2 + triangle_height) # along right edge
triangle = (
    cq.Workplane("XY")
    .polyline([
        (square_size/2, -square_size/2),
        (square_size/2 - triangle_base, -square_size/2),
        (square_size/2, -square_size/2 + triangle_height),
        (square_size/2, -square_size/2)  # close the triangle
    ])
    .close()
    .extrude(height)
)

# Cut the triangle from the square
final = result.cut(triangle)

# Export STL
final.val().exportStl("ToT.stl")