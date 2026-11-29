import cadquery as cq

# Step 1: Create the base square
square_size = 1.5
thickness = 0.09375
result = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(thickness)
)

# Step 2: Create the right triangle to cut from the bottom-right corner
triangle_base = 1.125      # along X (bottom edge)
triangle_height = 1.3125   # along Y (right edge)

# The bottom-left corner of the square is at (-(square_size/2), -(square_size/2))
# The bottom-right corner is at ((square_size/2), -(square_size/2))
# The triangle will have its right angle at the bottom-right corner
triangle_pts = [
    (square_size/2, -square_size/2),  # bottom-right corner (right angle)
    (square_size/2 - triangle_base, -square_size/2),  # move left along bottom edge
    (square_size/2, -square_size/2 + triangle_height) # move up along right edge
]

triangle = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(thickness)
)

# Step 3: Cut the triangle from the base square
final = result.cut(triangle)

# Step 4: Export to STL
final.val().exportStl("CoT_RS.stl")
