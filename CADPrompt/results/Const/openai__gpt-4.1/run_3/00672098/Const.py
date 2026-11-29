import cadquery as cq

# Step 1: Define main parameters
length = 0.337772
width = 0.75
height = 0.021792
side_margin = 0.01816
top_margin = 0.01816
extrusion_height = 0.01  # Small extrusion as per instruction

# Step 2: Calculate inner rectangle dimensions
diff_length = 2 * side_margin
inner_length = length - diff_length
inner_width = width - top_margin

# Step 3: Create the base
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 4: Create the inner rectangle to subtract for the U-shape
# The inner cutout should be correctly positioned,
# so that the U opens along the top (positive Y)
# We want to leave 'top_margin' from the top edge
# So the center of the inner rectangle should be at (0, (top_margin - width)/2)
# This makes the inner rectangle's top edge have 'top_margin' gap to the base's top edge.
# The centerY = -(width/2 - inner_width/2) + top_margin/2
centerY = -(width/2 - inner_width/2) + top_margin/2
inner_cut = (
    cq.Workplane("XY")
    .center(0, centerY)
    .rect(inner_length, inner_width)
    .extrude(height + 0.001)  # Add small tolerance so subtraction is safe
)

# Step 5: Subtract inner rectangle from base to form U-shape
u_shape = base.cut(inner_cut)

# Step 6: Extrude up from the top face - there are no pending wires, so we must sketch explicitly
# Instead of faces('>Z').workplane(), use Workplane on the top face's origin
final_obj = u_shape.faces('>Z').workplane(centerOption="CenterOfBoundBox").rect(length, width).extrude(extrusion_height)

# Export to STL
final_obj.val().exportStl("Const.stl")