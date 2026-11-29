import cadquery as cq

# Define dimensions
main_length = 0.636792
main_width = 0.56638
side_length = main_length + 2 * 0.113207
side_width = 0.141509
side_offset = (main_width - side_width) / 2
extrude_height = 0.099057
hole_diameter = 0.318396
hole_radius = hole_diameter / 2

# Create the main rectangle and immediately extrude to make a solid
main_body = cq.Workplane('XY').rect(main_length, main_width).extrude(extrude_height)

# Create side rectangles, position them, and extrude to make solids
side1 = cq.Workplane('XY').rect(side_length, side_width).translate((0, side_offset, 0)).extrude(extrude_height)
side2 = cq.Workplane('XY').rect(side_length, side_width).translate((0, -side_offset, 0)).extrude(extrude_height)

# Combine all shapes into one
combined = main_body.union(side1).union(side2)

# Subtract hole
hole = cq.Workplane('XY').center(0, 0).circle(hole_radius).extrude(extrude_height)
result = combined.cut(hole)

# Export STL file
result.val().exportStl('CTP.stl')