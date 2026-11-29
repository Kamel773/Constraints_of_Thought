import cadquery as cq

# Parameters
circle_diameter = 0.358436
rect_length = 0.192347  # along thermometer axis
rect_width = 0.592709  # across thermometer
rect_height = rect_width * 7
circle_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_from_top = 0.048552
extrude_depth = 0.029536

# Start a new workplane
result = cq.Workplane("XY")

# Draw the bulb (circle)
bulb = result.circle(circle_diameter/2)

# Rectangle position: center bottom edge of rectangle overlaps circle by 'circle_overlap'
# So, rectangle center y = (circle_diameter / 2) + (rect_height / 2) - circle_overlap
rect_center_y = (circle_diameter / 2) + (rect_height / 2) - circle_overlap

# Add rectangle
bulb_and_stem = bulb.moveTo(0, rect_center_y).rect(rect_width, rect_height, forConstruction=False)

# Now, cut the hole: position - near top edge of rectangle
# Rectangle's top Y: rect_center_y + rect_height/2
# Hole center y: (rect_center_y + rect_height/2) - hole_offset_from_top
hole_center_y = (rect_center_y + rect_height/2) - hole_offset_from_top
hole_center_x = 0  # centered in width

# Combine the 2D sketch for extrusion
thermometer_sketch = bulb_and_stem

# Extrude to 3D
thermometer = thermometer_sketch.extrude(extrude_depth)

# Cut out the hole
thermometer = thermometer.faces('>Z').workplane(centerOption='CenterOfMass')\
    .moveTo(hole_center_x, hole_center_y)\
    .hole(hole_diameter)

# Export as STL
thermometer.val().exportStl("ToT.stl")