import cadquery as cq

# Create a long cylinder with specified height and radius
result = cq.Workplane("XY").circle(0.27226).extrude(1.23718)

# Export the result as an STL file
result.val().exportStl("CoT.stl")