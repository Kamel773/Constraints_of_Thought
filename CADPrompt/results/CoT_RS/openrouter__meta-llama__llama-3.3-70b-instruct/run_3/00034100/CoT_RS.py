from cadquery import cq

# Create a rectangular block
result = cq.Workplane('XY').rect(0.47368, 0.31579).extrude(0.75)

# Position a cylinder above the midpoint of the rectangle and negatively extrude it through the block
result = result.faces('>Z').workplane().center(0.23684, 0.157895).circle(98103).extrude(-0.603868)

# Create a thin slit extending from the top of the circular hole to the shorter edge of the rectangle
result = result.faces('>Z').workplane().center(0.23684, 0.157895 - 7895 / 2).rect(0.007895,0.196132).cutThruAll()

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')