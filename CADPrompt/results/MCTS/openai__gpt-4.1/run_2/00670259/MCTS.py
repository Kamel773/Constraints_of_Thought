import cadquery as cq

# Constants (meters)
outer_width = 0.06
outer_length = 0.06
padding = 0.0045
extrude_height = 0.75
inner_width = outer_width - 2 * padding
inner_length = outer_length - 2 * padding

# Create the outer rectangle on XY plane
pipe = (
    cq.Workplane("XY")
    .rect(outer_width, outer_length)
    .rect(inner_width, inner_length)
    .extrude(extrude_height)
)

# Export as STL
pipe.val().exportStl("MCTS.stl")