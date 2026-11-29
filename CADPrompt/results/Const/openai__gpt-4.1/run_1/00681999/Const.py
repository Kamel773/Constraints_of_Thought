import cadquery as cq

# Parameters
width = 0.75
height = 0.5
depth = 0.25
square_side = width / 3  # 0.25

# Rectangle center is at (0, 0)
rectangle_center_x = 0
rectangle_center_y = 0
rectangle_top_edge_y = height / 2  # +0.25

# Square cutout positioning
cutout_center_x = rectangle_center_x  # Centered horizontally
cutout_top_edge_y = rectangle_top_edge_y  # Aligned to top edge
# So, cutout_center_y = cutout_top_edge_y - square_side/2
cutout_center_y = cutout_top_edge_y - (square_side / 2)  # 0.25 - 0.125 = 0.125

# Create base rectangle as a solid (extrude to create a thin plate)
base = cq.Workplane("XY").rect(width, height).extrude(depth)

# Create the square cutout as a solid (extrude to match base's depth)
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .rect(square_side, square_side)
    .extrude(depth)
)

# Subtract the square cutout from the rectangle to make the profile
result = base.cut(cutout)

# Export to STL
result.val().exportStl("Const.stl")