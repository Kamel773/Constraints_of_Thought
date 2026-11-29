import cadquery as cq

# Step 1: Define base dimensions
base_width = 0.440093
base_length = 0.143395  # (height in description corresponds to 'length' here)
base_height = 0.143395  # Extrusion depth for base

# Step 2: Create base solid
base = (
    cq.Workplane('XY')
    .rect(base_width, base_length)
    .extrude(base_height)
)

# Step 3: Define wall dimensions
wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.721321
# Note: 'width' is the X direction, 'length' is the Y direction
# The inner rectangle is smaller in X but longer in Y than the base

# Step 5: Fillet the inside corners of the inner rectangle (the inner cutout)
# offset2D() does NOT take 'fillet' as a parameter; filleting must be done using .fillet() on vertices
fillet_radius = 0.017381

# Step 6: Use the 2D profiles to create the wall area
# The best way is to create a face with two rectangles, fillet the inner, then extrude
wall_height = 0.131228
# Build the wall by using forConstruction and fillet inner rectangle
wall_profile = (
    base.faces('>Z').workplane(centerOption='CenterOfMass')
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length, forConstruction=True)
    .vertices((abs(wall_inner_width - wall_outer_width)/2, abs(wall_inner_length - wall_outer_length)/2))
    .fillet(fillet_radius)
)
walls = wall_profile.extrude(wall_height)

# Step 7: Combine base and walls
box = base.union(walls)

total_height = base_height + wall_height

# Step 8: Translate the box to the required center position
# Translate by (base.length/2 - 0.030417, base.width/2 - 0.030417 + 0.001564, total_height/2)
translate_x = base_length / 2 - 0.030417
translate_y = base_width / 2 - 0.030417 + 0.001564
translate_z = total_height / 2

final_box = box.translate((translate_x, translate_y, translate_z))

# Export as STL
final_box.val().exportStl("Const.stl")