import cadquery as cq

# The only valid options for centerOption are 'CenterOfBoundBox' (default) and 'CenterOfMass', but depending on CadQuery version the correct spelling is 'CenterOfMass' (case sensitive).
# Let's check that value. According to the error, 'centerOfMass' is not valid. It should be 'CenterOfMass'.

result = (
    cq.Workplane('XY')
      .rect(1.125, 1.5)
      .extrude(0.039474)
      .faces('<X')
      .workplane(centerOption='CenterOfMass')
      .pushPoints([(0, 1.5/2 - 0.098684), (0, -1.5/2 + 0.098684)])
      .hole(0.059211)
)
result.val().exportStl('CoV.stl')