import cadquery as cq

# Step 1: Create the rectangular block
length = 0.47368
width = 0.31579
height = 0.75
block = cq.Workplane("XY").box(length, width, height)

# Step 2: Position the cylinder for the hole
cyl_diameter = 0.196206
cyl_radius = cyl_diameter / 2
cyl_top_offset_below_top = 0.146132

# The block is centered at (0,0), so the midpoint is (0,0) in XY
# The top of the block is at height/2 in Z, so the top face of the cylinder is at (height/2 - cyl_top_offset_below_top)
cyl_top_z = height/2 - cyl_top_offset_below_top

# To ensure the cylinder cuts through, we'll make it longer than the block height
cyl_length = height + 2 * cyl_radius

# Step 3: Cut the circular hole
block = block.faces(">Z").workplane(origin=(0, 0, -cyl_top_offset_below_top)).center(0,0).hole(cyl_diameter, depth=height - cyl_top_offset_below_top + cyl_radius)

# Step 4: Create the thin slit
slit_width = 0.007895
slit_depth = 0.196132
slit_height = height

# The slit starts at the top of the hole (top face of cylinder)
# It must extend from the top of the hole toward the nearest short edge (width direction, since width < length)
# We'll assume it goes from the midpoint (0,0) in XY towards the nearest width edge
direction = 1 if 0 < 0 else -1  # but 0 == 0, so pick one (let's use -1 for negative Y)
# The end Y position is at -width/2 (short edge; negative direction)

# Slit center X is 0; slit center Y is at (from hole center (0,0) to edge -width/2 + slit_depth/2)
slit_start_y = 0  # starts at hole center
def get_slit_center_y():
    # The slit starts at the center (0,0) and extends towards the negative Y edge
    # So its center will be halfway between (0,0) and (-width/2 + slit_depth/2, 0)
    # But we want the slit to extend from the top of hole to the short edge
    # The slit is positioned so one end aligns with the hole's top, the other with the edge
    # For the cut, we can use a rectangular prism starting at the hole and extending to the edge
    slit_length = (width/2) - cyl_radius  # distance from hole edge to block edge
    return - (cyl_radius + slit_length/2)

# But for precise positioning, let's define slit as a rectangle from the edge of the circular hole (in -Y) to the block's -Y edge
slit_length = (width/2) - cyl_radius  # from hole edge to edge
slit_center_y = - (cyl_radius + slit_length/2)
slit_center_x = 0
slit_center_z = 0  # centered in Z

# The slit must be at the top face (Z = +height/2), so we will extrude downward (negative Z)
# We'll create the slit as a thin rectangle and cut it

# The slit rectangle will be created on the top face, offset in Y from the center, and extruded down to slit_depth

def make_slit():
    # Start at top (Z = +height/2)
    # The slit is narrow (width), long (slit_length), and deep (slit_depth)
    rect_center_y = - (cyl_radius + slit_length/2)
    rect_center_x = 0
    return (
        cq.Workplane("XY")
        .center(rect_center_x, rect_center_y)
        .rect(slit_width, slit_length)
        .workplane(offset=height/2)
        .extrude(-slit_depth)
    )

slit_cut = make_slit()

# Step 5: Cut the slit from the block
result = block.cut(slit_cut)

# Export
result.val().exportStl("Const.stl")