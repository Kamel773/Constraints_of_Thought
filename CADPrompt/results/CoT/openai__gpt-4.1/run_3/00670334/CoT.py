import cadquery as cq

# Step 1: Create a rectangle sketch
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Step 2: Add a centered circular hole
    .faces("<Z").workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")
