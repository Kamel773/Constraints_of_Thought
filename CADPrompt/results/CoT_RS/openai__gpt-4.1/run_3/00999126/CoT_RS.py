import cadquery as cq

# Dimensions
overall_length = 1.48234
overall_width = 0.413495
height = 0.039009

# Right cutoutr_cutout_length = 0.147465
r_cutout_width = 0.183609
r_cutout_offset = 0.115044  # from right edge

# Left cutout
l_cutout_length = 0.320737  # 3x longer than right
l_cutout_width = 0.187173
l_cutout_offset = 0.101171  # from left edge

# Shift parameters
x_shift = 0.008832
z_shift = height / 2

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw base rectangle
    .rect(overall_length, overall_width)
    # Right cutout
    .pushPoints([
        # Right cutout center position:
        # X: (right edge) - offset - (cutout length / 2)
        #    = (overall_length/2) - r_cutout_offset - (r_cutout_length/2)
        # Y: centered
        (
            (overall_length / 2) - r_cutout_offset - (r_cutout_length / 2),
            0.0
        )
    ])
    .rect(r_cutout_length, r_cutout_width)
    # Left cutout
    .pushPoints([
        # Left cutout center position:
        # X: (left edge) + offset + (cutout length / 2)
        #    = -(overall_length/2) + l_cutout_offset + (l_cutout_length/2)
        # Y: centered
        (
            -(overall_length / 2) + l_cutout_offset + (l_cutout_length / 2),
            0.0
        )
    ])
    .rect(l_cutout_length, l_cutout_width)
    # Extrude and cut the two rectangles
    .extrude(height)
    # Translate: X by x_shift, Z by z_shift (center vertically)
    .translate((x_shift, 0.0, z_shift))
)

# Export
result.val().exportStl("CoT_RS.stl")