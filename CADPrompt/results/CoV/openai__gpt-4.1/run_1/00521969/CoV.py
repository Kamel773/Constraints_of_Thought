import cadquery as cq
# The 'rect' method does not take a 'radius' argument. To create a rectangle with rounded corners, use 'workplane.rect(...).vertices().fillet(...)' after extrusion, or use 'workplane.rect(...).extrude(...).edges(...).fillet(...)' as in the code, but remove 'radius'.
result = cq.Workplane('XY').rect(0.74999, 0.73843).extrude(0.11078).edges('|Z').fillet(0.038)
result.val().exportStl('CoV.stl')