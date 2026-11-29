from cadquery import cq

# Create a new CadQuery assembly
assembly = cq

# Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units
result = (cq.Workplane("XY")
           .rect(0.75, 0.75)
           .extrude(0.25)
           )

# Sketch another square at the top-right corner of the original square with dimensions approximately 0.15 units by 0.15 units
small_square = (cq.Workplane("XY")
                .rect(0.15, 0.15)
                .translate((0.75 - 0.15, 0.75 - 0.15, 0.25))
                .extrude(-0.5)
                )

# Subtract the smaller square from the original square to create the effect of a missing chunk
final_result = result.cut(small_square)

# Save the result as an STL file
final_result.val().exportStl("CoT_RS.stl")