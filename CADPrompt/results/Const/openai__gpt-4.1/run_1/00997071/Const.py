import cadquery as cq

# Step 1: Define main rectangle dimensions
main_length = 0.636792
main_width = 0.56638

# Step 2: Define tab dimensions
extra_tab = 0.113207

tab_length = main_length + 2 * extra_tab  # 0.636792 + 0.113207*2
# tab_length = 0.863206

tab_width = 0.141509

# Step 3: Positions for tabs (centered on long edges)
# The main rectangle is centered at (0, 0), so its long edges are at y = +/- (main_width/2)
# Tabs are coplanar and aligned with the center of the long edge

tab1_center = (0, main_width / 2)
tab2_center = (0, -main_width / 2)

# Step 4: Create the 2D profile
result = (
    cq.Workplane("XY")
    # Main rectangle
    .rect(main_length, main_width)
    # First tab on top long edge
    .rect(tab_length, tab_width).translate((0, main_width / 2))
    # Second tab on bottom long edge
    .rect(tab_length, tab_width).translate((0, -main_width / 2))
    # Convert to a single profile
    .combine()  # ensures union of all sketches
)

# Step 5: Extrude the profile
height = 0.099057
solid = result.extrude(height)

# Step 6: Cut the central hole
hole_diameter = 0.318396
solid = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, height)

# Export the result
solid.val().exportStl("Const.stl")