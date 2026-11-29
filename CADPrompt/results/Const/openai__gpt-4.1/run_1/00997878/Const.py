import cadquery as cq

# Step 1: Define main rectangle dimensions
length = 0.448905
width = 0.75

# Step 2: Set block height such that width ≈ 2 × height
height = 0.375

# Step 9: Extrude height for the block (1/4 of block height)
extrude_height = 0.136861

# Step 4: Hole dimensions and count
hole_length = 0.328467
hole_width = 0.229927
holes_count = 2

# Step 5: Rounded corners for holes
hole_corner_radius = 0.025  # Chosen as a reasonable radius (< half the smallest hole dimension)

# Step 7: Space between holes (edge-to-edge)
distance_between_holes = 0.104015

# Step 6 & 8: Calculate hole positions (centered in X, symmetrical in Y)
# Total width occupied by both holes and the gap between them
holes_total_width = holes_count * hole_width + distance_between_holes

# The Y coordinates of the hole centers:
hole_center_ys = [-(distance_between_holes + hole_width)/2, (distance_between_holes + hole_width)/2]

# All holes are centered along the X axis
hole_center_x = 0  # Centered horizontally

# Step 3: Sketch main profile and cut holes
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Cut the two holes symmetrically
for y in hole_center_ys:
    block = (
        block.faces("<Z")
        .workplane(centerOption='CenterOfBoundBox')
        .center(hole_center_x, y)
        # Draw the rounded rectangle directly in the workplane sketch
        .rect(hole_length, hole_width)
        .fillet2D(hole_corner_radius)  # Use fillet2D for 2D sketch profiles
        .cutBlind(-extrude_height)
    )

# Export the block as STL
block.val().exportStl("Const.stl")