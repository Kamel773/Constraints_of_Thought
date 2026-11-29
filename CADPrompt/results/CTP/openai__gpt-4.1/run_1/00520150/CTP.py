import cadquery as cq

# Create a rectangle (outer shape)
wp = cq.Workplane('XY').rect(0.75, 0.75)
# Cut a smaller rectangle (inner shape) as a pocket
wp = wp.extrude(0.1875)  # Extrude to create a solid
wp = wp.faces('>Z').workplane().rect(0.375, 0.375).cutBlind(-0.01)  # Cut the inner rectangle slightly into the body
# Export as STL
wp.val().exportStl('CTP.stl')