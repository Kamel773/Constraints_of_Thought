import cadquery as cq

# Create a circle with radius 0.75 units on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.75)
    .extrude(0.20923)
)

# Export the result as an STL file
result.val().exportStl("CoT.stl")
