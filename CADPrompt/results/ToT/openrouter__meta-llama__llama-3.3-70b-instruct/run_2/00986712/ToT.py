from cadquery import cq

# Create a new CADQuery assembly
assembly = cq

# Create a sketch of a rectangle
rect = cq.Workplane('XY').rect(0.875, 0.15)

# Fillet the rectangle
filleted_rect = rect.fillet(0.25)

# Extrude the sketch to a height of 1.5 units
extruded_rect = filleted_rect.extrude(1.5)

# Create two small circular holes on the same side as the rounded corners
holes = (
    cq.Workplane('XY')
  .moveTo(-0.875/2 + 0.3/2 - 0.639071, 0.15/2 - 0.3/2)
  .circle(0.3/2)
  .extrude(-1.5)
    +
    cq.Workplane('XY')
  .moveTo(0.875/2 - 0.3/2 - 0.639071, 0.15/2 - 0.3/2)
  .circle(0.3/2)
  .extrude(-1.5)
)

# Subtract the holes from the extruded rectangle
result = extruded_rect.cut(holes)

# Export the result to an STL file
result.val().exportStl("ToT.stl")