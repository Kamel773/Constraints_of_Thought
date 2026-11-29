import cadquery as cq

# Parameters
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_offset_left = 0.228625

# Calculate useful points
left_edge_x = -length / 2
right_edge_x = length / 2
top_edge_y = width / 2
bottom_edge_y = -width / 2

# Position of the hole center
cutout_center_x = left_edge_x + cutout_offset_left
cutout_center_y = top_edge_y - (cutout_diameter / 2)

# Step 1: Sketch rectangle (centered at origin)
tag = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Fillet only the top two corners
# The correct selector syntax is to use the index, e.g. ":2" for the first two vertices (top-right and top-left)
wp = tag.vertices("<Y").fillet(fillet_radius)
# '<Y' selects vertices with the largest Y, i.e., the two top corners

# Step 3: Extrude to thickness
tag3d = wp.extrude(height)

# Step 4: Cut circular hole at specified position
result = tag3d.faces("<Z").workplane() \
    .center(cutout_center_x, cutout_center_y) \
    .hole(cutout_diameter)

# Export to STL
result.val().exportStl("Const.stl")