import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232  # (length/2 + 2*0.067116)
semi_radius = semi_diameter / 2

# 1. Create base rectangular prism
prism = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Create the semi-circle cutter
# The semi-circle needs to be centered on one of the long side faces (XZ), at the center of that face.
# We'll position the semi-circle such that its flat side is flush with the face, and its arc extends outward.
# The center of the long face is at y = width/2, so we want to cut from that face into the prism.

# We'll draw the semi-circle in the YZ plane, at x=0 (centered along the length), and position its flat side along the face y=width/2.
# To do this, make a workplane on the side face, sketch the semi-circle, and extrude through the height of the prism.
cutter = (
    cq.Workplane("XZ")
    .workplane(offset=width/2)  # Move to the positive Y face (one long side)
    .center(0, height/2)        # Move to the midpoint of the face in Z
    .moveTo(0, 0)
    .radiusArc((semi_radius, 0), -semi_radius)  # Draw flat side
    .threePointArc((semi_radius, 0), (0, semi_radius))  # Draw arc
    .threePointArc((0, semi_radius), (-semi_radius, 0))
    .close()
    .extrude(-height*2)  # Make sure it cuts fully through the prism
)

# 3. Subtract the semi-circle cutter from the prism
result = prism.cut(cutter)

# Export as STL
result.val().exportStl("MCTS.stl")