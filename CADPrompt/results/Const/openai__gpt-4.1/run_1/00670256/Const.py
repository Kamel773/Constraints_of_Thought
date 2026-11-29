import cadquery as cq

# Step 1: Define external dimensions
outer_length = 0.1875
outer_width = 0.1875

# Step 2: Extrusion height
extrude_height = 0.75

# Step 3: Internal padding and inner dimensions
internal_padding = 0.014063
inner_length = outer_length - 2 * internal_padding
inner_width = outer_width - 2 * internal_padding

# Step 4: Create outer rectangle and extrude
outer = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(extrude_height)
)

# Step 5: Create inner rectangle and extrude (for the void)
inner = (
    cq.Workplane("XY")
    .rect(inner_length, inner_width)
    .extrude(extrude_height)
)

# Step 6: Subtract inner from outer to form the pipe
pipe = outer.cut(inner)

# Step 7: Rotate pipe 90 degrees about the X-axis
pipe_rotated = pipe.rotate((0, 0, 0), (1, 0, 0), 90)

# Export the result
pipe_rotated.val().exportStl("Const.stl")