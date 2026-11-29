from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.875, 0.15)

# Extrude this sketch to a height of 1.5 units
rect = rect.extrude(1.5)

# Round two corners of the same long edge of the rectangle with a fillet radius of 0.25 units
rect = rect.edges("<>Z and <|START|> and <>X").fillet(0.25)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
holes = (
    cq.Workplane("XY")
   .circle(0.15)
   .extrude(-1.5)
   .translate([(0.875 - 0.3)/2 - 0.639071,0.15/2, 0])
   .union(
        cq.Workplane("XY")
       .circle(0.15)
       .extrude(-1.5)
       .translate([(0.875 + 0.3)/2 - 0.639071, 0.15/2, 0])
    )
)

# Subtract the holes from the result
result = rect.cut(holes)

# Save the output
result.val().exportStl("CoT_RS.stl")