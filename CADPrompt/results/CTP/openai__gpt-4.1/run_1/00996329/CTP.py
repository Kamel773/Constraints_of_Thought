import cadquery as cq

w = 0.333333
h = 0.083333
l = 0.75 - h

# Create the first rectangle and extrude
solid1 = cq.Workplane('XY').rect(h, l).extrude(w)
# Create the second rectangle and extrude
solid2 = cq.Workplane('XY').rect(w, h).extrude(w)

# Combine the two solids with a union
result = solid1.union(solid2)

# Export the result to STL
result.val().exportStl('CTP.stl')