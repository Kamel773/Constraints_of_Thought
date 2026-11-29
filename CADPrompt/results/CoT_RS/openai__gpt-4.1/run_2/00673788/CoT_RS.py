import cadquery as cq

# Step 1: Create the base square
square_length = 1.5
square = (
    cq.Workplane("XY")
    .rect(square_length, square_length)
    .extrude(0.09375)
)

# Step 2: Define the right triangle to cut
# Triangle vertices:
# (1.5, 0) (bottom-right corner)
# (1.5 - 1.125, 0) = (0.375, 0)
# (1.5, 1.3125) (up along right edge)
triangle_pts = [
    (1.5, 0),           # Bottom-right corner (right angle)
    (0.375, 0),         # Along bottom edge
    (1.5, 1.3125),      # Along right edge
]

# Step 3: Cut the triangle out of the square
triangle_cut = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(0.09375)
)

result = square.cut(triangle_cut)

# Export the result
result.val().exportStl("CoT_RS.stl")
