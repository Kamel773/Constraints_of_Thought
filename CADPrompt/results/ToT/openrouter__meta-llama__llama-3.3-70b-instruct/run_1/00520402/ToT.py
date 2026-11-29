from cadquery import cq

cq = cq
# Create a workplane at the origin
workplane = cq.Workplane("XY")
# Create a long, hollow cylinder
cylinder = workplane.circle(0.0392875).extrude(0.75).faces("<Z").fillet(0.01).circle(0.029159).extrude(0.75)
# Extrude the cylinder along its length
extruded_cylinder = cylinder.faces("<Z").wires().toPending().extrude(0.75, combine=True)
# Cut a semi-circular shape from the middle of the cylinder
cut = extruded_cylinder.faces("XY").wires().toPending().circle(0.039327).extrude(-0.375, combine=True)
# Rotate and position the cut to achieve the desired shape and orientation
cut = cut.rotate((0,0,0), (0,1,0), -90).translate((0, 0, 0.375))
# Perform the cut operation
cylinder = extruded_cylinder.cut(cut)
# Export the final result as an STL file
cylinder.val().exportStl("ToT.stl")