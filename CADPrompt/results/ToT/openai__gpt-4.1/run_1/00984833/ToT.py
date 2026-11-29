import cadquery as cq

# Dimensions
length = 0.475652
width_bottom = 0.049547
width_top = 0.198188
height = 0.317101

# Create bottom rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width_bottom)
    .extrude(height)
)

# Create top (narrower) rectangle and extrude on top
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(length, width_top)
    .extrude(height)
)

# Export to STL
result.val().exportStl("ToT.stl")