import cadquery as cq

# Dimensions
outer_length = 0.1875
outer_width = 0.1875
height = 0.75
padding = 0.014063
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer rectangle on the XY plane
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .rect(inner_length, inner_width)
    .extrude(height)
)

# Rotate 90 degrees around the x-axis
pipe = pipe.rotate((0,0,0), (1,0,0), 90)

# Export as STL
pipe.val().exportStl("MCTS.stl")