from cadquery import cq

cq = cq
# Create a workplane
wp = cq.Workplane("XY").center(0, 0)

# Draw the triangle
triangle = wp.polyline(
    [
        (-0.375, -0.36506), 
        (0.375, -0.36506), 
        (0, 0.5) 
    ]
).close().extrude(0.00472)

# Save the STL file
triangle.val().exportStl("ToT.stl")