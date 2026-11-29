import cadquery as cq

# Create the base square
square = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.09375)
)

# Define the triangle to cut from the bottom-right corner
# Bottom-right corner of square is at (0.75, -0.75)
triangle_pts = [
    (0.75, -0.75),  # right angle at bottom-right corner
    (0.75 - 1.125, -0.75),  # move left along bottom edge
    (0.75, -0.75 + 1.3125)  # move up along right edge
]

triangle_cut = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(0.09375)
)

# Cut the triangle from the square
final = square.cut(triangle_cut)

# Export to STL
final.val().exportStl("CoT.stl")
