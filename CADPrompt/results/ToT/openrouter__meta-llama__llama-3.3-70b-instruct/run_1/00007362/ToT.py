from cadquery import cq

# Create a new CAD Query workspace
result = cq.Workplane("XY").rect(0.75, 0.06429).extrude(0.03929)

# Position the prism such that its center aligns with the origin
result = result.translate((0, 0, -0.03929/2)).translate((-0.75/2, -0.06429/2, 0))

# Export the result as an STL file
result.val().exportStl("ToT.stl")