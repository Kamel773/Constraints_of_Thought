from cadquery import cq

# Create a sketch of a rectangle with a length of 0.875 units and a width of 0.15 units
rect = cq.Workplane('XY').rect(0.875, 0.15)

# Extrude this sketch to a height of 1.5 units
extruded_rect = rect.extrude(1.5)

# Round two corners of the same long edge of the rectangle with a fillet radius of 0.25 units
rounded_rect = extruded_rect.faces('>Z').fillet(0.25, both=True)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
holes = (
    cq.Workplane('XY')
   .pushLocation(cq.Vector(0.425+ 0.25, -0.075, 0))
   .circle(0.15)
   .extrude(1.5)
    +
    cq.Workplane('XY')
   .pushLocation(cq.Vector(0.425- 0.25, -0.075, 0))
   .circle(0.15)
   .extrude(1.5)
)

# Subtract the holes from the extruded rectangle and add padding
result = rounded_rect.cut(holes)

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')