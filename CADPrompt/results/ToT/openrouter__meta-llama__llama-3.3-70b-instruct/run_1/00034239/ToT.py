from cadquery import cq

cq = cq
# Create a workplane at the origin
result = (cq.Workplane("XY")
           # Create a rectangular prism
           .rect(1.5, 1.2)
           .extrude(0.15)
           # Create a large circular hole in the center
           .faces("<Z")
           .hole(0.675 / 2)
           # Create two smaller circular holes on the left and right sides
           .faces("<Z")
           .workplane(offset=0.033)
           .moveTo(-0.75 + 0.033 + 0.0984, 0)
           .hole(0.1968 / 2)
           .workplane(offset=0.033)
           .moveTo(0.75 - 0.033 - 0.0984, 0)
           .hole(0.1968 / 2)
           )
result.val().exportStl("ToT.stl")