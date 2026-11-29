import cadquery as cq
# The fillet argument is not valid for rect(). Use .edges().fillet() after extrusion
result = cq.Workplane('XY').rect(0.74999, 0.73843).extrude(0.11078)
# Apply fillet to vertical edges
d = 0.038
result = result.edges('|Z').fillet(d)
result.val().exportStl('CoV.stl')