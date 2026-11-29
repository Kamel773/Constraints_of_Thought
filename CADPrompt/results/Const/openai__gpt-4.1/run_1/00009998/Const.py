import cadquery as cq

# Parameters
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Step 1 & 2: Create the rectangular base, bottom on XY plane
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(rect_height)
)

# Step 3: Create the cylinder
# Step 4 & 5: Position cylinder so its base is on the top face of the rectangle,
# centered along width (Y), and very close to the short edge (X),
# with its center a distance of cyl_radius from the rectangle's min X edge.
cyl_center_x = -length / 2 + cyl_radius
cyl_center_y = 0
cyl_center_z = rect_height  # base sits on top face of rectangle

cylinder = (
    cq.Workplane('XY')
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=rect_height)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine the base and the cylinder
result = base.union(cylinder)

# Export the result
result.val().exportStl("Const.stl")