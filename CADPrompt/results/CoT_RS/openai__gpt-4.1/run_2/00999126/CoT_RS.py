import cadquery as cq

# Dimensions
total_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Right cutoutr_cutout_length = 0.147465
r_cutout_width = 0.183609
r_cutout_dist_from_right = 0.115044

# Left cutout
l_cutout_length = 0.320737  # three times right cutout length
l_cutout_width = 0.187173
l_cutout_dist_from_left = 0.101171

# Step 1: Create base rectangle, centered at (0,0)
base = (
    cq.Workplane("XY")
    .rect(total_length, base_width)
)

# Step 2: Cutout positions and sketches
# Y position for both cutouts: centered vertically (Y=0)

# Right cutout: position X
r_cutout_x = (total_length / 2) - r_cutout_dist_from_right - (r_cutout_length / 2)
r_cutout_y = 0

# Left cutout: position X
l_cutout_x = -(total_length / 2) + l_cutout_dist_from_left + (l_cutout_length / 2)
l_cutout_y = 0

# Add the cutouts as wires to be cut out
base = (
    base
    .rect(r_cutout_length, r_cutout_width, centered=True).translate((r_cutout_x, r_cutout_y, 0))
    .rect(l_cutout_length, l_cutout_width, centered=True).translate((l_cutout_x, l_cutout_y, 0))
    .consolidateWires()  # Ensure wires are combined if needed
)

# Step 3: Extrude the sketch to the specified height
obj = base.extrude(base_height)

# Step 4: Translate in X by 0.008832 and vertically by half the height
obj = obj.translate((0.008832, 0, base_height/2))

# Step 5: Export as STL
obj.val().exportStl("CoT_RS.stl")
