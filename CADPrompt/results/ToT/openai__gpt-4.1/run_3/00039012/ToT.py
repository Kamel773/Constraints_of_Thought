import cadquery as cq

# Dimensions in inches
inner_diameter = 0.70248
outer_diameter = 0.825
pipe_height = 0.75
flange_thickness = 0.01125

# Create the main pipe (hollow cylinder)
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(pipe_height)
)

# Create the thin flange at the bottom
flange = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(flange_thickness)
)

# Combine flange and pipe (flange at base)
result = flange.union(pipe.translate((0, 0, flange_thickness)))

# Export as STL
result.val().exportStl("ToT.stl")