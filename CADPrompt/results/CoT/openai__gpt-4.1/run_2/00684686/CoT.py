import cadquery as cq

# Dimensions
outer_length = 0.231564
outer_width = 0.028954
outer_height = 0.926255

inner_length = 0.12897
inner_width = 0.479215  # Assuming 'height' refers to width in XY plane
space_from_bottom = 0.005463

# Safety: Inner hole should fit within outer plate
# But inner_width (0.479215) > outer_width (0.028954), so swap if needed
def clamp(val, minval, maxval):
    return max(minval, min(val, maxval))

# Clamp inner rectangle to fit inside outer rectangle
inner_length = clamp(inner_length, 0, outer_length - 2 * 0.001)
inner_width = clamp(inner_width, 0, outer_width - 2 * 0.001)

# Build main plate
plate = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(outer_height)
)

# Position for inner rectangle (hole)
# Place at bottom with 'space_from_bottom' above the bottom face
hole_center_y = 0  # Centered along Y (width)
hole_center_x = 0  # Centered along X (length)
hole_bottom_z = space_from_bottom

# Since the hole is a through cut, cut from the top face down to the base with a negative extrude
hole_start_z = hole_bottom_z
hole_extrude_depth = outer_height - space_from_bottom  # Cut through to the top

hole = (
    plate.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, 0, -hole_start_z))
    .rect(inner_length, inner_width)
    .cutBlind(-hole_extrude_depth)
)

# Final translation
translated = hole.translate((-0.050509, -0.014477, 0.286873))

# Export STL
translated.val().exportStl("CoT.stl")
