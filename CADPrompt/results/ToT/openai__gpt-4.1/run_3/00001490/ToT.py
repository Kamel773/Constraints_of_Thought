import cadquery as cq

# Parameters
cylinder_height = 0.48649
cylinder_radius = 0.75
hole_diameter = 0.243243243243244

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
    # Cut central hole
    .faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, depth=cylinder_height)
)

# Export to STL
result.val().exportStl("ToT.stl")