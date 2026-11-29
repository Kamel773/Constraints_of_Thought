import cadquery as cq

# Parameters
tol = 1e-4
length = 1.10769
width = 0.474725
height = 0.18989
base_size = (length, width, height)

# Cylinder on top
cyl_diam = length / 2
cyl_height = width
cyl_offset = 0.25 * length  # Protrude by a quarter of its diameter

# Connector box
conn_box_size = (cyl_diam, cyl_diam, cyl_height / 2)

# Inner cutouts
inner_cyl_diam = 0.194358
inner_box_size = (inner_cyl_diam, inner_cyl_diam, height + cyl_height)

# Arm polyline
def make_arm_sketch():
    arm_pts = [
        (0, 0.316484),
        (-0.056, 0.483119),
        (length/2, 0.613244),
        (length/2, .434708)
    ]
    return cq.Workplane("XY").polyline(arm_pts).close()

# Start building
result = cq.Workplane("XY")
# 1. Base box
result = result.box(length, width, height)

# 2. Cylinder on top (partially protruding)
cyl_center_x = (length/2) - (cyl_diam/2) + cyl_offset
def top_of_base():
    return height/2 + cyl_height/2
result = result.union(
    cq.Workplane("XY")
    .center(cyl_center_x - length/2, 0)
    .workplane(offset=height/2)
    .circle(cyl_diam/2).extrude(cyl_height, both=False)
)

# 3. Connector box on top of cylinder
conn_box_z = height + cyl_height + (conn_box_size[2]/2)
result = result.union(
    cq.Workplane("XY")
    .center(cyl_center_x - length/2, 0)
    .workplane(offset=height + cyl_height)
    .box(*conn_box_size)
)

# 4. Subtract inner cylinder
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_center_x - length/2, 0)
    .workplane(offset=height/2)
    .circle(inner_cyl_diam/2).extrude(height + cyl_height + conn_box_size[2], both=False)
)

# 5. Subtract inner box
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_center_x - length/2, 0)
    .workplane(offset=height/2)
    .box(*inner_box_size)
)

# 6. Add arm (extruded polyline)
arm_sketch = make_arm_sketch()
arm_extrude = arm_sketch.extrude(width)
# Position arm on base (assume arm's Z at base top, and X at base left)
result = result.union(
    arm_extrude.translate((-(length/2), -(width/2), height/2))
)

# 7. Rotate and translate as required (example: no additional rotation)
# To position the assembly as desired, you can rotate/translate here if needed.

# 8. Export as STL
result.val().exportStl("CoT.stl")
