import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232

# 1. Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Sketch a semi-circle on the center of one of the long side faces (YZ face at X = -length/2)
#    The semi-circle will be centered on the face, with its flat edge along the bottom of the face (along -Y to +Y),
#    and its curved edge pointing outwards from the prism.

# 3. Create the semi-circle cutout as a workplane on the side face
#    The semi-circle's flat edge is aligned with the face, and its bulge is outside
#    We'll position the flat edge along the width of the face, and extrude (cut) through the prism

# Use the side face at X = -length/2
semi_circle = (
    result
    .faces("<X")  # Select the face at minimum X (-length/2)
    .workplane(centerOption="CenterOfBoundBox")  # Use the valid centerOption
    .center(0, 0)  # Centered in the face's Y-Z plane
    .moveTo(-semi_diameter/2, 0)  # Start at left end of the semicircle
    .radiusArc((semi_diameter/2, 0), -(semi_diameter/2))  # Draw the bottom straight edge
    .threePointArc((0, semi_diameter/2), (-semi_diameter/2, 0))  # Draw the arc back to start
    .close()
    .cutBlind(-width)  # Cut through the entire width (along +X direction)
)

# Export the result as STL
semi_circle.val().exportStl("MCTS.stl")