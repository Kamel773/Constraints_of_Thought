import cadquery as cq

# Step 1: Create a right triangle sketch on the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),  # origin
        (0.20312, 0),  # base
        (0, 0.20312),  # height
        (0, 0)  # close the triangle
    ])
    .close()
    .extrude(0.75)  # Step 2: Extrude
)

# Step 3: Rotate the solid -90 degrees about the Y-axis
rotated = triangle.rotate((0, 0, 0), (0, 1, 0), -90)

# Step 4: Export as STL
rotated.val().exportStl("CoT_RS.stl")
