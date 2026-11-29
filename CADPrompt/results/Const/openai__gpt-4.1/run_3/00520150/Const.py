import cadquery as cq

# Step 1: Define parameters for the L-shape
length = 0.75  # total length (X direction)
width = 0.75   # total width (Y direction)
height = 0.1875  # extrusion height

# Dimensions of the rectangle to cut out from the top right
cut_length = 0.5
cut_width = 0.5

# Create the L-shaped solid using extrude and cut
l_shape = (
    cq.Workplane("XY")
    .rect(length, width)                       # Draw base rectangle
    .extrude(height)                           # Extrude to height
    .faces(">Z").workplane()                  # Go to top face
    .center(length/2 - cut_length/2, width/2 - cut_width/2)  # Position for cut
    .rect(cut_length, cut_width)               # Draw cut rectangle on the top
    .cutBlind(-height)                         # Cut down through the entire thickness
)

# Export as STL
l_shape.val().exportStl("Const.stl")