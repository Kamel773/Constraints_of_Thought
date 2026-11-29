import cadquery as cq

# Parameters (all in meters)
outer_length = 0.06  # width and depth of outer rectangle
outer_height = 0.75  # extrusion height
padding = 0.0045  # wall thickness on all sides
inner_length = outer_length - 2 * padding  # width and depth of inner rectangle

# Create the outer box
outer = cq.Workplane("XY").box(outer_length, outer_length, outer_height, centered=[True, True, False])

# Create the inner box (for hollow region)
inner = (
    cq.Workplane("XY")
    .box(inner_length, inner_length, outer_height + 0.002, centered=[True, True, False])  # Slightly taller to ensure cut
    .translate((0, 0, -0.001))  # Shift down a tiny bit to ensure through cut
)

# Subtract inner box from outer box to make the pipe
pipe = outer.cut(inner)

# Export as STL
pipe.val().exportStl("CoT.stl")