import cadquery as cq

# Dimensions in inches
inner_dia = 0.70248
outer_dia = 0.825
pipe_height = 0.75
flange_height = 0.01125

# Create the hollow pipe (inner cylinder)
pipe = (
    cq.Workplane("XY")
    .circle(inner_dia / 2)
    .extrude(pipe_height)
)

# Create the flange as a thin ring at the base
flange = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(flange_height)
)

# Combine pipe and flange
pipe_with_flange = flange.union(pipe)

# Export as STL
pipe_with_flange.val().exportStl("CoT.stl")