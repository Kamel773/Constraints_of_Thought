import cadquery as cq

# Create a cylinder, extrude both ways
result = cq.Workplane('XY').circle(0.3).extrude(1.5, both=True)

# On top face, create rectangle (removing 'center' since it's not a valid argument)
result = result.faces('>Z').workplane().rect(0.235, 0.6).extrude(-0.292, combine='cut')

# Export as STL
result.val().exportStl('CTP.stl')