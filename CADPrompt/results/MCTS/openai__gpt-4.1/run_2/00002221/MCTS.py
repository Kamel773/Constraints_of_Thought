import cadquery as cq

# Dimensions
length = 0.0625     # Short side of each rectangle
width  = 0.75       # Long side (edge to be joined)
height = 0.0034     # Extrusion height (thickness)

# Create the first plate ("floor") on the XY plane, extruded upward
floor = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# The second plate ("wall") will be placed perpendicular to the first,
# with its long edge (width) aligned to the long edge (width) of the floor.
# We'll place its lower edge precisely at the top face of the floor, and
# its short edge (length) overlapping the length of the floor.

# To do this:
# - Sketch the second rectangle on the YZ plane.
# - Position it so that its bottom edge sits on the top of the floor (z = height)
# - Its long edge (width = 0.75) aligned with the floor's width direction (Y),
#   and its short edge (length = 0.0625) aligned with the floor's X direction.
# - Center it along Y; its X position must bring it flush to the floor's long edge (e.g., at X = length/2)

# Create the second plate ("wall")
wall = (
    cq.Workplane("YZ")
    .center(0, 0)  # Start at origin
    .rect(length, width)
    .extrude(height)
    # Move the wall so its bottom edge sits on the floor's top face, and its long edge aligns with the floor's long edge
    .translate((length/2, 0, height/2 + width/2))
    # Explanation: after extrusion, the wall's centroid is at (0, 0, height/2) in its local YZ system
    # To align with the floor, move in X by length/2 (so that the wall's edge is flush with floor's edge at X = +length/2),
    # in Y by 0 (centered), in Z by height/2 + width/2 (bottom at floor's top, centered in width)
)

# Combine both plates
assembly = floor.union(wall)

# Export
assembly.val().exportStl("MCTS.stl")