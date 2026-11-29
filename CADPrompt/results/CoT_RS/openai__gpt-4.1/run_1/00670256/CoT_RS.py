import cadquery as cq

# Dimensions
outer_length = 0.1875  # X
outer_width = 0.1875   # Y
height = 0.75          # Z
padding = 0.014063

# Inner rectangle dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer box
pipe = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, height, centered=(True, True, False))
    # Hollow out the inside
    .faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .rect(inner_length, inner_width, forConstruction=False)
    .cutBlind(-height)
    # Rotate 90 degrees around the x-axis
    .rotate((0,0,0), (1,0,0), 90)
)

# Export as STL
pipe.val().exportStl("CoT_RS.stl")
