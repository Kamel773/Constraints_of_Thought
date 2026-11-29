import cadquery as cq

# Dimensions
length = 0.475652
width_bottom = 0.049547
width_top = 0.198188
height = 0.317101

# Create the bottom rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width_bottom)
    .extrude(height)
)

# Create the top rectangle (narrower), center it, and extrude on top
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(length, width_top)
    .extrude(height)
)

# Export to STL
result.val().exportStl("CoT.stl")