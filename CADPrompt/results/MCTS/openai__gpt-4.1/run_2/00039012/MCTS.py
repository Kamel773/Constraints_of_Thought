import cadquery as cq

# Dimensions in inches
dia_inner = 0.70248  # Inner diameter of pipe
height_pipe = 0.75   # Height of pipe
dia_outer = 0.825    # Outer diameter of flange
height_flange = 0.01125  # Height of flange (very thin)

# 1. Create the thin flange at the base
town = (
    cq.Workplane('XY')
    .circle(dia_outer / 2)
    .circle(dia_inner / 2)
    .extrude(height_flange)
)

# 2. Create the main pipe body (hollow cylinder), positioned on top of the flange
town = (
    town
    .faces('>Z').workplane()
    .circle(dia_inner / 2)
    .extrude(height_pipe)
)

# Export the result as STL
town.val().exportStl("MCTS.stl")