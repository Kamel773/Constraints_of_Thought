import cadquery as cq

# Step 1: Sketch base square
base_size = 0.75
base = (
    cq.Workplane("XY")
    .rect(base_size, base_size)
    .extrude(0.25)
)

# Step 2 & 3: Cut a 0.15 x 0.15 square from top-right corner
cut_size = 0.15
# The top-right corner of the base is at (base_size/2, base_size/2)
# The cut square's top-right corner should align with this point,
# so its center is shifted -cut_size/2 along both X and Y from that point.
cut_center_x = (base_size / 2) - (cut_size / 2)
cut_center_y = (base_size / 2) - (cut_size / 2)

result = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(cut_center_x, cut_center_y)
    .rect(cut_size, cut_size)
    .cutBlind(-0.5)
)

# Export as STL
result.val().exportStl("MCTS.stl")