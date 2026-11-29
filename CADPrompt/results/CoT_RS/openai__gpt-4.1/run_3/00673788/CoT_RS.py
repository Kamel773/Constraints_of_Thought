import cadquery as cq

# Step 1: Create the base square
length = 1.5
height = 0.09375
square = cq.Workplane("XY").rect(length, length).extrude(height)

# Step 2: Define triangle points (right angle at bottom-right corner, (1.5, 0) in XY)
# Bottom edge: 1.125 units left from bottom-right
# Right edge: 1.3125 units up from bottom-right
triangle_pts = [
    (1.5, 0),  # bottom-right (right angle)
    (1.5 - 1.125, 0),  # bottom-right shifted left along bottom
    (1.5, 0 + 1.3125)  # bottom-right shifted up along right edge
]

# Step 3: Cut the triangle from the bottom-right corner
triangle_cut = (
    cq.Workplane("XY")
    .polyline(triangle_pts + [triangle_pts[0]])  # close the triangle
    .close()
    .extrude(height)
)

result = square.cut(triangle_cut)

# Step 4: Export to STL
result.val().exportStl("CoT_RS.stl")
