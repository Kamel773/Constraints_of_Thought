import cadquery as cq

length_rect = 1.08869
width_rect = 0.870954
fillet_radius = 0.217746
tag_thickness = 0.108869
hole_diameter = 0.195965
offset_x = 0.228625

# 1. Create rectangle and extrude
# 2. Drill the hole
# 3. THEN fillet (avoid fillet builder failure near hole)
tag = (
    cq.Workplane('XY')
    .rect(length_rect, width_rect)
    .extrude(tag_thickness)
)
# Calculate hole center
hole_center_x = -length_rect / 2 + offset_x
hole_center_y = width_rect / 2 - fillet_radius - hole_diameter / 2

# Drill the hole
result = (
    tag.faces('>Z')
      .workplane(centerOption='CenterOfMass')  # Corrected centerOption capitalization
      .center(hole_center_x, hole_center_y)
      .hole(hole_diameter)
)
# Fillet only the outer vertical edges to avoid touching the hole
result = result.edges('|Z').fillet(fillet_radius)

# Export to STL
result.val().exportStl('CTP.stl')