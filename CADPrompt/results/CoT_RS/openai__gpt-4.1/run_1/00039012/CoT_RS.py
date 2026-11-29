import cadquery as cq

# Parameters (in inches)
inner_dia = 0.70248
outer_dia = 0.825
pipe_height = 0.75
flange_height = 0.01125

# Step 1: Create the main pipe as a hollow cylinder (tube)
pipe = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(pipe_height)
)

# Step 2: Create the thin flange at the base
# Flange is an annulus (ring) from inner_dia to outer_dia, at base, height = flange_height
flange = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(flange_height)
)

# Step 3: Combine pipe and flange
result = flange.union(pipe)

# Export as STL
result.val().exportStl("CoT_RS.stl")