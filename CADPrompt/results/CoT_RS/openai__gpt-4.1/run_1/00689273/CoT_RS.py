import cadquery as cq

# Parameters
d_cyl = 0.651607  # diameter of cylinder
h_cyl = 0.325804  # height (width) of cylinder
block_w = 0.201998  # width of block (across cylinder)
block_h = 0.065161  # height of block (vertical)
block_l = 0.839006  # length of block (extrusion away from cylinder)

# Create main cylinder
whistle = cq.Workplane("XY").circle(d_cyl/2).extrude(h_cyl)

# Positioning for the rectangular block
# Place it so its width is centered on cylinder
# The block sits on top and is slightly raised (e.g., 0.01 units above top)
margin_z = 0.01  # small margin above the cylinder top
block_z = h_cyl + margin_z + block_h/2

# The block is centered along Y, and extrudes along X direction
# We'll place its back edge flush with the cylinder's curved surface (X = d_cyl/2), and let it stick out forward
block_x = d_cyl/2 + (block_l/2)  # block is extruded outwards from the cylinder's edge

block = (
    cq.Workplane("XY")
    .transformed(offset=(block_x, 0, block_z))
    .box(block_l, block_w, block_h, centered=(True, True, True))
)

# Combine
result = whistle.union(block)

# Export
result.val().exportStl("CoT_RS.stl")