import cadquery as cq

# Dimensions (in inches)
inner_diameter = 0.70248
outer_diameter = 0.825
pipe_height = 0.75
flange_thickness = 0.01125

# Create the hollow pipe (inner wall)
pipe = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(pipe_height)
)

# Create the thin flange at the base
flange = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(flange_thickness)
)

# Combine flange and pipe
pipe_with_flange = flange.union(pipe.translate((0, 0, flange_thickness)))

# Export as STL
pipe_with_flange.val().exportStl("CoT_RS.stl")