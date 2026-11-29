import cadquery as cq

# Define dimensions
outer_size = 0.23077
padding = 0.023077
inner_size = outer_size - 2 * padding  # 0.18462
length = 0.75

# Create the outer square in the XZ plane and extrude along Y
outer_pipe = (
    cq.Workplane('XZ')
    .center(0, 0)
    .rect(outer_size, outer_size)
    .extrude(length, both=False)
)

# Create the inner (hole) square, centered, and cut it out by extruding negatively along Y
pipe_with_hole = (
    outer_pipe
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .rect(inner_size, inner_size)
    .extrude(-length, both=False)
)

# Export to STL
pipe_with_hole.val().exportStl("CoT.stl")
