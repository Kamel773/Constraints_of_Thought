import cadquery as cq

# Create a box
result = cq.Workplane().box(0.5,0.5, 0.633333)

cylinder = cq.Workplane().circle(0.158333).extrude(0.116667)

cylinder = cylinder.translate((0, 0, 0.633333- 0.116667)) # Move the cylinder to the top of the box

result = result.union(cylinder)

cavity = cq.Workplane().box(0.411666, 0.411666, 0.533333).translate((0.044167, 0.044167, 0.633333 + 0.05))

result = result.cut(cavity)

result = result.translate((0, 0, -0.633333))

result.val().exportStl("CoV.stl")