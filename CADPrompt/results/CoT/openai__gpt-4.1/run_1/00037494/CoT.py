import cadquery as cq

# Dimensions
outer_dim = 0.23077  # Outer square side length
padding = 0.023077   # Padding from each side
inner_dim = outer_dim - 2 * padding  # Inner square side length
length = 0.75        # Extrusion length

# Create the outer square and extrude along Y-axis
outer_pipe = (
    cq.Workplane("XZ")
    .rect(outer_dim, outer_dim)
    .extrude(length)
)

# Create the inner (hole) square and cut it out by extruding negatively
pipe_with_hole = (
    outer_pipe
    .faces("<Y").workplane(centerOption="CenterOfMass")
    .rect(inner_dim, inner_dim)
    .extrude(-length)
)

# Export the result as STL
pipe_with_hole.val().exportStl("CoT.stl")
