import cadquery as cq

# Step 1: Create the main (base) cylinder
base_diameter = 1.5
base_height = 0.06
base_cylinder = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Step 2: Create the top (smaller) cylinder, concentric with the base, sitting on top
top_diameter = 0.75
top_height = 0.375
top_cylinder = (
    cq.Workplane("XY")
    .circle(top_diameter/2)
    .extrude(top_height)
    .translate((0, 0, base_height))
)

# Step 3: Create the rectangle (cutout) to be subtracted from the base cylinder
cut_length = 0.21    # along X
cut_width = 0.45     # along Y (width)
cut_height = base_height + 0.01  # ensure it cuts all the way through

# Calculate X offset so that the rectangle is on the right side, with 0.12 units padding from the edge
cut_x = (base_diameter/2) - 0.12 - (cut_length/2)
cut_y = 0  # aligned along Y center
cut_z = base_height/2  # center Z at mid-thickness of the base

cut_rect = (
    cq.Workplane("XY")
    .center(cut_x, cut_y)
    .rect(cut_length, cut_width)
    .extrude(cut_height, both=True)
)

# Step 4: Subtract the rectangle from the base cylinder
base_cut = base_cylinder.cut(cut_rect)

# Step 5: Combine the cut base cylinder and the top cylinder
final_object = base_cut.union(top_cylinder)

# Export the result
final_object.val().exportStl("Const.stl")