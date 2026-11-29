import cadquery as cq

# Parameters
inner_diam = 0.70248  # inches
outer_diam = 0.825    # inches
pipe_height = 0.75    # inches
flange_thickness = 0.01125  # inches

# Create the thin flange (outer circle, very thin)
flange = (
    cq.Workplane('XY')
    .circle(outer_diam / 2)
    .extrude(flange_thickness)
)

# Create the pipe (hollow cylinder)
pipe = (
    cq.Workplane('XY')
    .circle(inner_diam / 2)
    .extrude(pipe_height)
)

# Combine: Add the flange to the pipe, and subtract the pipe's inner volume from the flange
# Also, cut the inner hole through the flange (if needed)
result = (
    flange
    .union(pipe)
    .cut(
        cq.Workplane('XY')
        .circle(inner_diam / 2)
        .extrude(flange_thickness)
    )
)

result.val().exportStl("CoT.stl")