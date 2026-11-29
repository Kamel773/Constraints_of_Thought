import cadquery as cq

# Step 1: Create main rectangle for the base plate
length = 1.5
width = 0.413793
extrude_height = 0.031034

# Step 2: Extrude the rectangle to form the base plate
base_plate = cq.Workplane("XY").rect(length, width).extrude(extrude_height)

# Step 3: Calculate cutout rectangle dimensions
cutout_length = (length - 1.28276) / 2  # (1.5 - 1.28276)/2
cutout_width = width - 0.31034         # 0.413793 - 0.31034

# Step 4-5: Create the cutout rectangle, apply fillets to two corners on the longer edge
# The longer edge is the cutout_length
# We will create the rectangle at (0,0), fillet the two corners at one long edge.
def make_cutout():
    w = cutout_width
    l = cutout_length
    fillet_rad = 0.025
    pts = [
        (0, 0),
        (l, 0),
        (l, w),
        (0, w)
    ]
    # Create 2D sketch and extrude to make a solid
    wp = cq.Workplane("XY").polyline(pts).close()
    cutout_profile = wp.extrude(0.001)  # Thin extrusion just to get a solid
    bottom_face = cutout_profile.faces("<Z")
    # Apply fillet to the two vertices at (0,0) and (l,0)
    # Using string selector, as these are the vertices at minimal Y (bottom edge)
    cutout_with_fillet = bottom_face.vertices("<Y and <X or <Y and >X").fillet(fillet_rad)
    # Return the solid with filleted corners
    return cutout_with_fillet.val()

# Step 6: Place two cutouts symmetrically along the length
cutout_offset_x = (length / 2) - (cutout_length / 2)
cutout_center_y = 0  # Centered along width
cutout_z = extrude_height / 2  # Center of plate

cutout1 = make_cutout().translate((cutout_offset_x, 0, cutout_z))
cutout2 = make_cutout().translate((-cutout_offset_x, 0, cutout_z))

# Step 7: Negatively extrude (cut) the cutouts through the plate
# Use the cut operation with the solids directly
result = base_plate.cut(cutout1).cut(cutout2)

# Export STL
result.val().exportStl("Const.stl")