import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_length = 1.44759
inner_width = 1.44759
inner_fillet = 0.13103

# Create the outer square with rounded corners (2D)
outer_shape = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
)

# Extrude the 2D profile to create a 3D solid
result = outer_shape.extrude(height)

# Apply fillet AFTER extruding, once we have a solid
result = result.edges().fillet(outer_fillet)

# Hollow out the interior with the inner square (also filleted corners)
# (Do not apply fillet before extrude, since it is a wire, not a solid)
result = (
    result.faces("+Z")
    .workplane()
    .rect(inner_length, inner_width)
    .extrude(-height)
    .edges().fillet(inner_fillet)
)

# Center the object vertically
result = result.translate((0, 0, height / 2))

# Export to STL
result.val().exportStl("CoT.stl")
