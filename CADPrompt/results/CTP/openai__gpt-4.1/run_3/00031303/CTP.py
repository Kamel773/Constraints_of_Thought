import cadquery as cq
rect_length = 0.75
rect_width = 0.75
semi_diameter = 0.75
extrude_height = 0.16071
hole_diameter = 0.267857

# Start the workplane
wp = (cq.Workplane('XY')
      .moveTo(0, 0)
      .rect(rect_width, rect_length, centered=True)
      )
# Extrude
result = wp.extrude(extrude_height)
# Add hole through Center of Mass
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, depth=extrude_height)
# Export STL
result.val().exportStl('CTP.stl')