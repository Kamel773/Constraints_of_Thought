import cadquery as cq

# Parameters
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222  # 1/3 of rectangle width
cyl_height = 0.666667

# Small epsilon to keep cylinder just off the edge (arbitrarily small)
epsilon = 1e-5

# Step 1 & 2: Create rectangular base at z=0
rect = (
    cq.Workplane('XY')
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Step 3: Create cylinder
# Step 4: Position cylinder base flush with top of rectangle
# Step 5: Place cylinder near one short edge, centered along width
# Rectangle's min x is at -rect_length/2, so cylinder center x = -rect_length/2 + cyl_radius + epsilon
cyl_center_x = -rect_length/2 + cyl_radius + epsilon
cyl_center_y = 0  # Centered along width
top_of_rect = rect_height  # Since base is at z=0

cyl = (
    cq.Workplane('XY')
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=top_of_rect)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine solid bodies
result = rect.union(cyl)

# Export as STL
result.val().exportStl("Const.stl")