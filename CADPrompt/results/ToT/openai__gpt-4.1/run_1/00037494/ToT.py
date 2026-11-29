import cadquery as cq

# Parameters
d_outer = 0.23077  # Outer square dimension
thickness = 0.023077  # Padding on each side
d_inner = d_outer - 2 * thickness  # Inner square dimension
extrude_len = 0.75

# Create outer square in XZ plane and extrude along Y
outer_pipe = (
    cq.Workplane("XZ")
    .rect(d_outer, d_outer)
    .extrude(extrude_len, both=False)
)

# Create inner square (hole), same center, extrude negatively along Y
pipe_with_hole = (
    outer_pipe.faces("<Y").workplane(centerOption="CenterOfBoundBox")
    .rect(d_inner, d_inner)
    .extrude(-extrude_len, both=False)
)

# Export to STL
pipe_with_hole.val().exportStl("ToT.stl")