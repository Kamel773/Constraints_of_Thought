import cadquery as cq

# Parameters
outer_width = 0.1875
outer_length = 0.1875
internal_padding = 0.014063
extrusion_height = 0.75

inner_width = outer_width - 2 * internal_padding
inner_length = outer_length - 2 * internal_padding

# Step 1: Define the outer rectangle profile
outer_profile = cq.Workplane("XY").rect(outer_width, outer_length)

# Step 2: Define the inner rectangle profile (for hollow region)
inner_profile = cq.Workplane("XY").rect(inner_width, inner_length)

# Step 3: Extrude the outer profile
outer_extrusion = outer_profile.extrude(extrusion_height)

# Step 4: Extrude the inner profile
inner_extrusion = inner_profile.extrude(extrusion_height)

# Step 5: Subtract inner from outer to create pipe
pipe = outer_extrusion.cut(inner_extrusion)

# Step 6: Rotate the pipe 90 degrees around the X axis
pipe_rotated = pipe.rotate((0, 0, 0), (1, 0, 0), 90)

# Export to STL
pipe_rotated.val().exportStl("Const.stl")