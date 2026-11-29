import cadquery as cq

# Parameters (all in meters)
outer_length = 0.06      # width of rectangle (x)
outer_width = 0.06       # depth of rectangle (y)
height = 0.75            # extrusion height (z)
padding = 0.0045         # wall thickness on all sides

# Compute inner dimensions
inner_length = outer_length - 2*padding
inner_width = outer_width - 2*padding

# Create the outer rectangle
outer = cq.Workplane("XY").rect(outer_length, outer_width).extrude(height)

# Create the inner cutout
inner = cq.Workplane("XY").rect(inner_length, inner_width).extrude(height)

# Subtract inner from outer to make the pipe
pipe = outer.cut(inner)

# Export as STL
pipe.val().exportStl("CoT.stl")
