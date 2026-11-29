import cadquery as cq

# Parameters
cylinder_height = 0.375
cylinder_diameter = 1.5
cutout_diameter = 0.237219

# Create main cylinder
result = (
    cq.Workplane('XY')
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Create center cutout
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(cutout_diameter)
)

# Export to STL
result.val().exportStl("CoT.stl")