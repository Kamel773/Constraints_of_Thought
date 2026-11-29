import cadquery as cq

# Parameters
length = 0.75   # Overall length of the bounding square
width = 0.75    # Overall width
height = 0.1875 # Extrusion height

# 'L' thickness (computed from cutout size)
l_leg_thickness = 0.1875
cutout_length = length - l_leg_thickness  # 0.5625
cutout_width = width - l_leg_thickness    # 0.5625

# Step 1: Create the base rectangle and extrude to height
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Cutout a square from one corner (top right corner, assuming origin at center)
# The cutout will be positioned so its lower left corner is at (length/2 - cutout_length, width/2 - cutout_width)
cutout_center_x = (length/2 - cutout_length) + cutout_length/2
cutout_center_y = (width/2 - cutout_width) + cutout_width/2

result = (
    result
    .faces("<Z")
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_length, cutout_width)
    .cutBlind(-height-0.01)  # Cut slightly deeper to ensure full removal
)

# Export as STL
result.val().exportStl("Const.stl")