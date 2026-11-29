import cadquery as cq

# Dimensions
outer_length = 0.1875  # along X
outer_width = 0.1875   # along Y
height = 0.75          # extrusion height (along Z initially)
padding = 0.014063     # wall thickness on all sides

# Calculate inner rectangle dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create outer box
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(height)
    # Hollow it out
    .faces(">Z")
    .workplane()
    .rect(inner_length, inner_width)
    .cutBlind(-height)
    # Rotate 90 degrees around X-axis
    .rotate((0,0,0), (1,0,0), 90)
)

# Export to STL
pipe.val().exportStl("CoT.stl")
