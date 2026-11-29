import cadquery as cq

# Dimensions
length = 0.0625     # short edge (x)
width = 0.75        # long edge (y)
height = 0.0034     # plate thickness (z)

# First plate: on XY plane, extruded upward
plate1 = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Second plate: on YZ plane, extruded along X, positioned so its long edge aligns with first plate's long edge at y=width/2
# Place the second plate so that its bottom long edge coincides with the top face of the first plate, forming a right angle
# The intersection ("corner") is at (x=0, y=width/2, z=0)

# The second plate is on the YZ plane, so its short edge runs along Z, its long edge runs along Y
# We want its bottom long edge at z=0, its x=0 face at x=length/2 (so it attaches to the side of the first plate)
# Center its Y position with the first plate

# The second plate's local origin is at its center
# To align its bottom long edge at z=0, need to shift it up by height/2 in Z
# To align its x=0 face at x=length/2, shift by length/2 in X
# Center Y at 0

plate2 = (
    cq.Workplane('YZ')
    .workplane(offset=length/2)         # Move to x=length/2
    .center(0, 0)
    .rect(height, width)                # On YZ, short edge is height (Z), long is width (Y)
    .extrude(length)
    .translate((0, 0, height/2))       # Raise so bottom edge is at z=0 (since extrude goes along X)
)

# Combine the plates
assembly = plate1.union(plate2)

# Export as STL
assembly.val().exportStl("MCTS.stl")