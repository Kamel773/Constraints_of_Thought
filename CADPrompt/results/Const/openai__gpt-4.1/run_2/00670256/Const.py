import cadquery as cq

# Parameters
length = 0.1875
width = 0.1875
extrusion_height = 0.75
internal_padding = 0.014063

# Calculate inner rectangle dimensions
inner_length = length - 2 * internal_padding
inner_width = width - 2 * internal_padding

# Step 1: Create the outer rectangular profile
outer = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrusion_height)
)

# Step 3: Create the inner rectangular profile and extrude it
inner = (
    cq.Workplane("XY")
    .rect(inner_length, inner_width)
    .extrude(extrusion_height)
)

# Step 5: Subtract the inner from the outer to create the pipe
pipe = outer.cut(inner)

# Step 6: Rotate the pipe 90 degrees around the x-axis
pipe_rotated = pipe.rotate((0,0,0), (1,0,0), 90)

# Export
pipe_rotated.val().exportStl("Const.stl")