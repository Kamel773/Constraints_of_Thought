import cadquery as cq

# Dimensions in meters
outer_length = 0.06
outer_width = 0.06
extrusion_height = 0.75
padding = 0.0045

inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer box
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(extrusion_height)
    # Hollow out the center
    .faces(">Z").workplane(invert=True)
    .rect(inner_length, inner_width)
    .cutBlind(-extrusion_height)
)

# Export as STL
result.val().exportStl("ToT.stl")