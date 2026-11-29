from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Create a sketch of a rectangle with a length of 0.875 units and a width of 0.15 units
rect = result.rect(0.875, 0.15)

# Extrude this sketch to a height of 1.5 units
rect = rect.extrude(1.5)

# Round two corners of the same long edge of the rectangle with a fillet radius of 0.25 units
rect = rect.faces('>Z').fillet(0.25, [1, 3])

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
holes = (cq.Workplane("XY")
        .moveTo(-0.875/2 + 0.15/2 + 0.3/2 - 0.639071, 0.15/2)
        .circle(0.3/2).extrude(-1.5)
        .union(cq.Workplane("XY")
                .moveTo(0.875/2 - 0.15/2 - 0.3/2 - 0.639071, 0.15/2)
                .circle(0.3/2).extrude(-1.5)))

# Subtract the holes from the rectangle
result = rect.cut(holes)

# Save the result to an STL file
result.val().exportStl("CoT.stl")