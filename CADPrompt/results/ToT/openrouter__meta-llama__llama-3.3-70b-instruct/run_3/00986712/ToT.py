from cadquery import cq

# Create a new CADQuery assembly
assembly = cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.875, 0.15)

# Fillet two corners of the same long edge of the rectangle
fillet_rect = rect.fillet(0.25)

# Extrude the sketch to a height of 1.5 units
extruded_rect = fillet_rect.extrude(1.5)

# Fillet two corners of the same long edge of the extruded rectangle
fillet_extruded_rect = extruded_rect.faces("<Z").fillet(0.25, [0, 3])

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
holes = (
    cq.Workplane("XY")
  .moveTo(-0.875/2 + 0.25 + 0.15/2 - 0.639071, 0.15/2 - 0.639071)
  .circle(0.3/2)
  .extrude(-1.5)
    +
    cq.Workplane("XY")
  .moveTo(0.875/2 - 0.25 - 0.15/2 - 0.639071, 0.15/2 - 0.639071)
  .circle(0.3/2)
  .extrude(-1.5)
)

# Subtract the holes from the filleted extruded rectangle
result = fillet_extruded_rect.cut(holes)

# Export the result as an STL file
result.val().exportStl("ToT.stl")