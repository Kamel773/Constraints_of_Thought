import cadquery as cq

# Step 1: Define dimensions
length = 0.75  # X direction (overall length)
width = 0.5    # Y direction (overall width)
height = 0.75  # Z direction (overall height)

cutout_length = 0.25  # X direction (cutout slot length)
cutout_height = 0.5   # Y direction (cutout slot height, same as width)
cut_depth = 0.25      # Z direction (how deep to cut down)

# Step 2: Create the base solid
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Position the cutout rectangle on the top face, centered in X, aligned with top Y edge
# The center of the cutout rectangle in Y should be at the top edge (width/2) minus half its height
# In CadQuery, (0,0) is at the center of the face
cutout_center_x = 0  # Centered in X
top_edge_y = (width / 2)
cutout_center_y = top_edge_y - (cutout_height / 2)

cutout = (
    base.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_length, cutout_height)
    .cutBlind(-cut_depth)
)

# Export as STL
cutout.val().exportStl("Const.stl")