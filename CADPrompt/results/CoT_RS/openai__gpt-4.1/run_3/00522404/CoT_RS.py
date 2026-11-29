import cadquery as cq

# Dimensions
base_length = 0.307377
base_width = 0.307377
base_thickness = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# Create the square base on X-Z plane (workplane 'XZ')
result = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Create the main body of the pillar, centered, on top of the base
result = (
    result
    .faces("+Y")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
