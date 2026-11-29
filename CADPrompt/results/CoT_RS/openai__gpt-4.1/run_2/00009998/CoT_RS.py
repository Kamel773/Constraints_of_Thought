import cadquery as cq

# Parameters
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Step 1: Create extruded rectangle
rect = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(rect_height)
)

# Step 2: Place cylinder very close to one edge (assume on the long side, flush with the edge)
cyl_center_x = (length/2) - (cyl_radius)  # just inside the positive X edge
cyl_center_y = 0  # centered along width

# Step 3: Add cylinder on top face
model = (
    rect.union(
        cq.Workplane('XY')
        .moveTo(cyl_center_x, cyl_center_y)
        .workplane(offset=rect_height)
        .circle(cyl_radius)
        .extrude(cyl_height)
    )
)

# Export as STL
model.val().exportStl("CoT_RS.stl")