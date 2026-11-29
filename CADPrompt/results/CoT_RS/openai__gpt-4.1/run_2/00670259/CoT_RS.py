import cadquery as cq

# Parameters (all in meters)
outer_length = 0.06
outer_width = 0.06
extrusion_height = 0.75
padding = 0.0045

# Calculate inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer box
outer = cq.Workplane("XY").box(outer_length, outer_width, extrusion_height, centered=(True, True, False))

# Create the inner box (to cut out for the pipe)
inner = cq.Workplane("XY").box(inner_length, inner_width, extrusion_height + 0.002, centered=(True, True, False)).translate((0, 0, -0.001))

# Subtract inner from outer to make the pipe
pipe = outer.cut(inner)

# Export to STL
pipe.val().exportStl("CoT_RS.stl")
