import cadquery as cq

# Parameters
col_width = 0.416667          # Width of vertical columns
beam_width = 0.083333         # Width of horizontal beam
height = 0.475                # Extrusion height
hole_diam = 0.1375            # Diameter of hole
outer_width = 1.0             # Total outer width of the U (can be adjusted)
outer_height = 0.6            # Total height of the U (can be adjusted)

# Calculate inner rectangle size
inner_width = outer_width - 2 * col_width
inner_height = outer_height - beam_width

# Create the U-shaped 2D profile (outer rectangle with inner cutout)
u_shape = (
    cq.Workplane('XY')
    .rect(outer_width, outer_height)
    .rect(inner_width, inner_height)
    .extrude(height)
)

# Center of the horizontal surface (bottom of the U)
hole_x = 0  # Centered on X
top_of_beam_y = -(outer_height / 2) + (beam_width / 2)  # Center of bottom beam

# Add the hole on the bottom face (which is at -Z after extrusion)
result = (
    u_shape
    .faces('<Z')
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diam)
)

# Export to STL
result.val().exportStl('CoT.stl')
