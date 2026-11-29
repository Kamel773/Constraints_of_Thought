from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY")
           # Create the main square
          .rect(1.1056, 1.22951)
           # Extrude the main square to the desired depth
          .extrude(0.122951)
           # Create a new workplane for the first rectangle
          .faces(">Z")
          .rect(1.76342, 0.368852)
          .extrude(0.368852 * 2)
           # Create a new workplane for the second rectangle
          .workplane(offset=1.22951 / 2)
          .rect(1.76342, 0.368852)
          .extrude(0.368852 * 2)
           # Export the result as an STL file
          .val().exportStl("ToT.stl")
          )