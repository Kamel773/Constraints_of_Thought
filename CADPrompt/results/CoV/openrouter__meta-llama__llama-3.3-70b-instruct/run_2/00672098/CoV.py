import cadquery as cq
# Create a workplane and draw a box
result = cq.Workplane('XY').box(0.337772, 0.75, 0.021792)
# Select the top face of the box and draw a rectangle
result = result.faces('+Z').rect(0.337772 -2*0.01816, 0.75 - 2*0.01816).cutThruAll()
# To fix the error, we need to create a workplane with the face of the object we want to extrude
result = result.faces('+Z').wires().toPending()
result = result.extrude(0.021792, combine=True)
# Export the result as an STL file
result.val().exportStl('CoV.stl')