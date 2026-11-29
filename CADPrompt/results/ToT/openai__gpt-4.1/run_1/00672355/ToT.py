import cadquery as cq

# Dimensions
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # ~4/5 of diameter
rect_length = 0.7
rect_height = 0.0275  # ~1/10th width
rect_extrude = 0.2375  # ~1/2 cyl height

# Cylinder
result = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

# Rectangle (centered on top face of cylinder)
rect_center_z = cyl_height  # top face of cylinder
rect_base = (
    cq.Workplane("XY")
    .workplane(offset=rect_center_z + rect_height/2)
    .rect(rect_width, rect_length)
    .extrude(rect_extrude)
)

# Combine
final = result.union(rect_base)

# Export
final.val().exportStl("ToT.stl")