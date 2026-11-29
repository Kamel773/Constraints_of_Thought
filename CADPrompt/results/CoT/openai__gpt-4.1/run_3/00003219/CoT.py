import cadquery as cq

# Create a long cylinder with the specified dimensions
result = (
    cq.Workplane("XY")
    .circle(0.27226)
    .extrude(1.23718)
)

# Export to STL file
result.val().exportStl("CoT.stl")