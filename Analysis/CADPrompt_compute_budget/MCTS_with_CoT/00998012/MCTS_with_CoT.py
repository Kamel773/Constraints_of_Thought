import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape arm dimensions
l_arm1_length = 0.234375  # short arm (width)
l_arm1_height = 0.328125  # short arm (height)
l_arm2_length = base_length  # long arm (length)
l_thickness = 0.234375  # thickness of the L arms
l_extrude_height = 0.234375  # extrude both arms by this thickness vertically

# Step 1: Create the base rectangle
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 2: Sketch the L-shape on top of the base block
# The L is to be aligned with one corner (let's use the lower left when looking down the -Z axis)
# We'll create the L-shape profile as a wire using lines

# Coordinates for the L profile in local XY (relative to the base corner at (-(base_length/2), -(base_width/2)))
l_profile = [
    (0, 0),
    (l_arm1_length, 0),
    (l_arm1_length, l_arm2_length - l_thickness),
    (l_arm2_length, l_arm2_length - l_thickness),
    (l_arm2_length, l_arm2_length),
    (0, l_arm2_length),
    (0, 0)
]

# Position L shape at the top face of the base, bottom left corner
l_wp = base.faces("+Z").workplane(centerOption="CenterOfMass")\
    .transformed(offset=( -base_length/2, -base_width/2, 0 ))

l_shape = (
    l_wp.polyline(l_profile).close().extrude(l_arm1_height)
)

# Combine base and L-shape
result = base.union(l_shape)

# Center the structure vertically by translating half the base height upward
result = result.translate((0, 0, base_height/2))

result.val().exportStl("MCTS_with_CoT.stl")