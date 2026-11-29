import cadquery as cq

# All dimensions in inches
inner_diameter = 0.70248
outer_diameter = 0.825
pipe_height = 0.75
flange_height = 0.01125

# Step 1: Create the main pipe's outer cylinder
pipe_outer = cq.Workplane("XY").circle(outer_diameter/2).extrude(pipe_height)

# Step 2: Create the flange as a thin outer cylinder at the base
flange = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .extrude(flange_height)
)

# Step 3: Merge the flange with the main pipe body
pipe_with_flange = pipe_outer.union(flange)

# Step 4: Hollow out the pipe by removing the inner volume
pipe_final = (
    pipe_with_flange
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(inner_diameter/2)
    .extrude(pipe_height, combine=False)
)
result = pipe_with_flange.cut(pipe_final)

# Export STL
result.val().exportStl("Const.stl")