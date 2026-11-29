import cadquery as cq

# Parameters
base_length = 0.75     # Length of the U base (X direction)
base_width = 0.3       # Width of the U (Y direction)
wall_thickness = 0.09  # Wall thickness
base_height = 0.15     # Height of the U base extrusion
upright_height = 0.45  # Total height including upstanding elements

# Calculate wall thickness so that closing bar is 0.45 units wider than U's width
closing_bar_width = base_width + 0.45

# Build the U-shape base (first build outer, extrude, then cut inner)
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
    # Now cutout the inner profile to form the 'U'.
    .faces("<Z").workplane()  # Go to top face of base
    .rect(base_length - 2*wall_thickness, base_width - wall_thickness)
    .cutBlind(-base_height)  # Cut downwards through the whole base
)

# Build the upstanding legs of the U
leg_height = upright_height - base_height
leg_length = wall_thickness
leg_width = base_width

# Left leg
left_leg = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=((-(base_length/2)+(leg_length/2)), 0, 0))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)

# Right leg
right_leg = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=((base_length/2)-(leg_length/2), 0, 0))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)

# Add the legs to the base
result = result.union(left_leg).union(right_leg)

# Closing rectangle across the open end of the U
closing_bar_length = leg_length  # Same as wall_thickness
closing_bar_height = upright_height
closing_bar_pos_x = 0  # Centered on x
closing_bar_pos_y = (base_width/2) + (closing_bar_width/2 - base_width/2)  # Place it to close the open part

closing_bar = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .transformed(offset=(0, closing_bar_pos_y, 0))
    .box(base_length, closing_bar_width, closing_bar_height, centered=(True, True, False))
)

# Fuse the closing bar
result = result.union(closing_bar)

# Export the result
result.val().exportStl("MCTS.stl")