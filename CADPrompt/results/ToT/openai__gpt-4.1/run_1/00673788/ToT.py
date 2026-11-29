import cadquery as cq

# Square base parameters
square_size = 1.5
height = 0.09375

# Triangle cutout parameters
triangle_base = 1.125    # along X, bottom edge
triangle_height = 1.3125 # along Y, right edge

# Create the base square
part = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(height)
)

# Define triangle in XY plane, right angle at bottom right of square
# The square's bottom left is at (-(square_size/2), -(square_size/2)), bottom right at (+(square_size/2), -(square_size/2))
# Triangle points (in XY):
# P0: (square_size/2, -square_size/2)                     -- right angle, bottom right corner
# P1: (square_size/2 - triangle_base, -square_size/2)     -- left along bottom
# P2: (square_size/2, -square_size/2 + triangle_height)   -- up along right edge

p0 = (square_size/2, -square_size/2)
p1 = (square_size/2 - triangle_base, -square_size/2)
p2 = (square_size/2, -square_size/2 + triangle_height)

triangle = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2])
    .close()
    .extrude(height + 1)  # ensure the cut goes all the way through
)

# Cut the triangle from the base square
result = part.cut(triangle)

# Export as STL
result.val().exportStl("ToT.stl")