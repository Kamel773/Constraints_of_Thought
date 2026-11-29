import cadquery as cq

# Step 1: Define parameters
length = 1.5
width = 0.40625
extrude_height = 0.023438
hole_diameter = 0.046875

# Padding values
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Step 2: Create the base plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Step 3: Compute hole positions
# Hole 1: centered along width, near one end
hole1_x = -length / 2 + side_padding
hole1_y = 0

# Hole 2: near opposite end, offset from left edge, width padding from bottom
hole2_x = -length / 2 + (length - left_padding)
hole2_y = -width / 2 + width_padding

# Hole 3: near opposite end, offset from right edge, width padding from top
hole3_x = -length / 2 + (length - right_padding)
hole3_y = width / 2 - width_padding

# Step 4: Cut the holes through the plate
plate_with_holes = (
    plate
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y)
    ])
    .hole(hole_diameter)
)

# Step 5: Translate the part so the base is at Z=0
final_part = plate_with_holes.translate((0, 0, extrude_height / 2))

# Export STL
final_part.val().exportStl("Const.stl")