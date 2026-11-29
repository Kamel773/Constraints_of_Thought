import cadquery as cq

# === Parameters ===
length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
hole_height = height

# Paddings
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# === Step 1: Create rectangular base ===
base = (
    cq.Workplane("XY")
    .rect(length, width, centered=False)  # bottom-left at (0,0)
    .extrude(height)
)

# === Step 2: Define cylindrical hole geometry ===
# All holes have same diameter and height

# === Step 3: First hole - centered along width, near left end ===
hole1_x = left_padding
hole1_y = width / 2  # centered along width
hole1_z = height / 2  # center of thickness

# === Step 4: Second hole - near right end, width padding from edge ===
hole2_x = length - right_padding
hole2_y = width_padding
hole2_z = height / 2

# === Step 5: Third hole - symmetric to hole2 across width ===
hole3_x = length - right_padding
hole3_y = width - width_padding
hole3_z = height / 2

# === Step 6: Subtract holes ===
result = (
    base
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    # Hole 1
    .pushPoints([(hole1_x, hole1_y)])
    .hole(hole_diameter, depth=hole_height)
    # Hole 2
    .pushPoints([(hole2_x, hole2_y)])
    .hole(hole_diameter, depth=hole_height)
    # Hole 3
    .pushPoints([(hole3_x, hole3_y)])
    .hole(hole_diameter, depth=hole_height)
)

# === Step 7: Translate up so base is at Z=0 ===
final_part = result.translate((0, 0, height / 2))

# Export
final_part.val().exportStl("Const.stl")