import cadquery as cq

# Rectangle base dimensions
length = 0.25
width = 0.75
height = 0.02

# Cylinder parameters
cyl_dia = 0.07
cyl_rad = cyl_dia / 2
cyl_height = 0.04

# Create the rectangle base
base = cq.Workplane('XY').rect(length, width).extrude(height)

# Positioning for cylinders: on one end (let's use the -length/2 edge), side by side along the width
cyl_offset_x = -length / 2 + cyl_rad
# Place the two cylinders symmetrically along the width
cyl_spacing = cyl_dia + 0.01  # 0.01 units gap between cylinders

total_cyl_width = cyl_dia * 2 + 0.01
first_cyl_y = -total_cyl_width / 2 + cyl_rad
second_cyl_y = total_cyl_width / 2 - cyl_rad

# Move to the top face, then to the end, then place two circles side by side
result = (
    base
    .faces('>Z')
    .workplane(centerOption="CenterOfBoundBox")
    .center(cyl_offset_x, first_cyl_y)
    .circle(cyl_rad)
    .center(0, second_cyl_y - first_cyl_y)
    .circle(cyl_rad)
    .extrude(cyl_height)
)

result.val().exportStl("MCTS_with_CoT.stl")