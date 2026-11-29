from cadquery import cq

# Define the dimensions of the upright columns.
column_length = 0.05
-column_width = 0.35
# Define the dimensions of the horizontal section.
section_length = 1.175
section_width = 0.3
# Sketch a block 'U'-shaped object with the given dimensions.
result = (cq.Workplane("XY")
          .rect(section_length, section_width)
          .extrude(0.025)
          .faces("<Z")
          .workplane(centerOption="CenterOfMass")
          .rect(0.35, column_length)
          .extrude(0.725)
          .faces("<Z")
          .workplane(centerOption="CenterOfMass")
          .rect(0.35, column_length)
          .extrude(0.725)
          .faces(">Z")
          .workplane(centerOption="CenterOfMass")
          .rect(section_length, section_width)
          .extrude(-0.025))
# Combine the extruded columns and section to form the inverted table.
result = result.union(result.mirror("XY"))
# Save the result as an STL file.
result.val().exportStl("Const.stl")