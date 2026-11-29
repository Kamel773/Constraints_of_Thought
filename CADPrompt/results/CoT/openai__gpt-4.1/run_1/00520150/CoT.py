import cadquery as cq

# Dimensions
length = 0.75      # X-direction
width = 0.75       # Y-direction
height = 0.1875    # Z-direction (extrusion)
leg_width = 0.25   # Width of each 'L' leg

# Create the full square base
result = cq.Workplane("XY").box(length, width, height)

# Cut the inner square to form the 'L' shape
cutout = cq.Workplane("XY").box(length - leg_width, width - leg_width, height * 2).translate(((leg_width)/2, (leg_width)/2, 0))

# Subtract the cutout from the base
l_shape = result.cut(cutout)

# Export to STL
l_shape.val().exportStl("CoT.stl")