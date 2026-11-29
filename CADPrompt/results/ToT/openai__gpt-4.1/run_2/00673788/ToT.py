import cadquery as cq

# Define parameters
square_size = 1.5
height = 0.09375
triangle_base = 1.125      # along bottom edge
triangle_height = 1.3125   # along right edge

# Create the large square and extrude
main = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(height)
)

# Triangle points (bottom-right corner at (square_size/2, -square_size/2))
p0 = (square_size/2, -square_size/2)  # bottom-right corner
p1 = (square_size/2 - triangle_base, -square_size/2)  # left along X (on bottom edge)
p2 = (square_size/2, -square_size/2 + triangle_height)  # up along Y (on right edge)

# Create and extrude the triangle for cutting
triangle_cut = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2])
    .close()
    .extrude(height)
)

# Cut the triangle from the main solid
result = main.cut(triangle_cut)

# Export to STL
result.val().exportStl("ToT.stl")