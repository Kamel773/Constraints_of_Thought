import cadquery as cq

# Parameters (all in inches)
inner_diameter = 0.70248
outer_diameter = 0.825
pipe_height = 0.75
flange_thickness = 0.01125

# Step 1: Create the pipe body as a solid cylinder (will hollow out later)
pipe_body = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(pipe_height)
)

# Step 2: Create the flange as a thin disk at the base (z=0)
flange = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(flange_thickness)
)

# Step 3: Concentric alignment (both start at z=0)
# No transformation required; both start at the same place.

# Step 4: Union flange and pipe body
pipe_with_flange = flange.union(pipe_body)

# Step 5: Hollow the pipe by cutting with an inner diameter cylinder that goes through the whole height
hollow_cutter = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(pipe_height)
)
pipe_final = pipe_with_flange.cut(hollow_cutter)

# Output STL
pipe_final.val().exportStl("Const.stl")