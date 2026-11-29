from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.875, 0.15)

# Fillet two corners of the same long edge of the rectangle
filleted_rect = rect.fillet(0.25).edges("<X|>X").fillet(0.25)

# The issue is that the fillet operation is being applied twice without creating a solid in between.
# We can fix this by creating a solid after the first fillet operation.
filleted_rect = rect.fillet(0.25).val().edges("<X|>X").fillet(0.25)

# Extrude the sketch to a height of 1.5 units
extruded_rect = filleted_rect.extrude(1.5)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
holes = (cq.Workplane("XY")
        .moveTo(-0.875/2 + 0.15/2 + 0.3/2 -0.639071, 0.15/2 - 0.3/2 -0.639071)
        .circle(0.3/2).extrude(-1.5)
        .moveTo(0.875/2 - 0.15/2 - 0.3/2 -0.639071, 0.15/2 - 0.3/2 -0.639071)
        .circle(0.3/2).extrude(-1.5))

# Subtract the holes from the extruded rectangle
result = extruded_rect.cut(holes)

# Save the result as an STL file
result.val().exportStl("CoT.stl")