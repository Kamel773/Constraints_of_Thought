import cadquery as cq

# Dimensions
outer_length = 0.1875  # X direction
outer_width = 0.1875   # Y direction
height = 0.75          # Z direction
padding = 0.014063     # Wall thickness on each side

# Calculate inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create outer box
outer = cq.Workplane("XY").box(outer_length, outer_width, height)

# Create inner box (for hollow, to cut out)
inner = (
    cq.Workplane("XY")
    .box(inner_length, inner_width, height + 0.02)  # Slightly taller to ensure full cut
    .translate((0, 0, 0))
)

# Subtract inner from outer to make the pipe
pipe = outer.cut(inner)

# Rotate 90 degrees around x-axis
pipe = pipe.rotate((0, 0, 0), (1, 0, 0), 90)

# Export as STL
pipe.val().exportStl("CoT_RS.stl")