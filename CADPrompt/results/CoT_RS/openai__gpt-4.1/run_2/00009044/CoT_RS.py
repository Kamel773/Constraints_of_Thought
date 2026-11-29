import cadquery as cq

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(1.5/2)
    .extrude(0.375)
)

# Cut the small circular hole at the center
diameter_cutout = 0.237219
result = (
    result
    .faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .hole(diameter_cutout)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")