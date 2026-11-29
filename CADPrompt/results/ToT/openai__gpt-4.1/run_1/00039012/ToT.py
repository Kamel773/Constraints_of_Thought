import cadquery as cq

# Dimensions (in inches)
inner_diameter = 0.70248
pipe_height = 0.75
outer_diameter = 0.825
flange_thickness = 0.01125

# Start with the inner cylinder (pipe)
pipe = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(pipe_height)
)

# Now make the thin flange at the base
flange = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(flange_thickness)
    .cut(
        cq.Workplane("XY").circle(inner_diameter / 2).extrude(flange_thickness)
    )
)

# Combine pipe and flange
pipe_with_flange = pipe.union(flange)

# Export as STL
pipe_with_flange.val().exportStl("ToT.stl")