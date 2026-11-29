import cadquery as cq

# Parameters
diameter = 0.75
rect_length = diameter
rect_width = diameter
extrude_height = 0.16071
cutout_diameter = diameter / 4  # 0.1875

# Sketch the rectangle (on XY plane, bottom at y=0)
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(extrude_height)
)

# Add the semi-circle at the bottom (centered at bottom edge of rectangle)
semi_circle_center_y = -rect_width / 2
semi_circle = (
    cq.Workplane("XY")
    .center(0, semi_circle_center_y)
    .circle(diameter / 2)
    .extrude(extrude_height)
    .intersect(
        cq.Workplane("XY")
        .center(0, semi_circle_center_y)
        .rect(diameter, diameter/2, centered=True)
        .extrude(extrude_height)
    )
)

tag = base.union(semi_circle)

# Cut out the small circle at the center of the semi-circle
cutout = (
    cq.Workplane("XY")
    .center(0, semi_circle_center_y)
    .circle(cutout_diameter / 2)
    .extrude(extrude_height)
)

result = tag.cut(cutout)

# Export to STL
result.val().exportStl("ToT.stl")