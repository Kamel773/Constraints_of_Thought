import cadquery as cq

# Dimensions
outer_dim = 0.23077  # Outer square side length
padding = 0.023077   # Wall thickness
inner_dim = outer_dim - 2 * padding  # Inner square side length
length = 0.75        # Extrusion length

# Create the outer square in the XZ plane, then extrude along Y
outer = (
    cq.Workplane("XZ")
    .rect(outer_dim, outer_dim)
    .extrude(length, both=False)
)

# Create the inner square at the same origin, extrude negatively to create the hole
pipe = (
    outer
    .faces("+Y")
    .workplane(centerOption="CenterOfMass")
    .rect(inner_dim, inner_dim)
    .extrude(-length, both=False)
)

# Export the result as STL
pipe.val().exportStl("CoT_RS.stl")