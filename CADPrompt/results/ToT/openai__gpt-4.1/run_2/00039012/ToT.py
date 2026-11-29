import cadquery as cq

# Dimensions in inches
d_inner = 0.70248  # Inner diameter of pipe
h_pipe = 0.75      # Height of pipe
d_outer = 0.825    # Outer (flange) diameter
h_flange = 0.01125 # Height/thickness of flange

# Start a new workplane
pipe = (
    cq.Workplane("XY")
    # Make the flange (outer diameter, thin)
    .circle(d_outer / 2).circle(d_inner / 2).extrude(h_flange)
    # Make the pipe (inner diameter, tall)
    .faces("<Z").workplane()
    .circle(d_inner / 2).extrude(h_pipe)
)

# Export as STL
pipe.val().exportStl("ToT.stl")