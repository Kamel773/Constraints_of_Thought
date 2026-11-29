from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.875, 0.15)

# Extrude the sketch to a height of 1.5 units
extruded_rect = rect.extrude(1.5)

# Fillet two corners of the same long edge of the rectangle
filleted_rect = extruded_rect.faces("<Z").fillet(0.25)

# Create two small, evenly-spaced circular holes
holes = (cq.Workplane("XY")
        .moveTo(-0.875/2 + 0.3/2 + 0.05, 0.15/2 - 0.3/2 - 0.05)
        .circle(0.3/2)
        .extrude(-1.5)
        .union(cq.Workplane("XY")
               .moveTo(0.875/2 - 0.3/2 - 0.05, 0.15/2 - 0.3/2 - 0.05)
               .circle(0.3/2)
               .extrude(-1.5)))

# Subtract the holes from the extruded rectangle
result = filleted_rect.cut(holes)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")