import cadquery as cq

# Parameters
total_length = 0.1875  # X direction
width = 0.1875         # Y direction
height = 0.75          # Extrusion height (Z direction)
padding = 0.014063     # Internal padding on all sides

# Outer rectangle
outer = cq.Workplane('XY').rect(total_length, width).extrude(height)

# Inner rectangle (subtracted for hollow)
inner_length = total_length - 2 * padding
inner_width = width - 2 * padding
inner = (
    cq.Workplane('XY')
    .rect(inner_length, inner_width)
    .extrude(height)
)

# Make the pipe by subtracting inner from outer
pipe = outer.cut(inner)

# Rotate 90 degrees around the x-axis
pipe = pipe.rotate((0,0,0), (1,0,0), 90)

# Export as STL
pipe.val().exportStl("CoT_RS.stl")