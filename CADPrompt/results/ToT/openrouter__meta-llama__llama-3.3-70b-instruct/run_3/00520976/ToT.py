from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.25)

# Create a smaller square at the top-right corner
small_square = (cq.Workplane("XY")
                  .rect(0.15, 0.15)
                  .translate((0.75- 0.15, 0.75- 0.15, 0.25))
                  .extrude(-0.5))

# Subtract the smaller square from the original object
result = result.cut(small_square)

# Export the result as an STL file
result.val().exportStl("ToT.stl")