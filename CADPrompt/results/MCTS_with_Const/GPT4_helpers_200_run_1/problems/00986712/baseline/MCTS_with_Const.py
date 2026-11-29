import cadquery as cq
length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_pad = -0.639071
wp = cq.Workplane("XY")
base = wp.rect(length, width)
# Fillet only the two top corners (Y == +width/2)
# Correct selector: use ==, not >, and syntax is 'Y == value & abs(X) > value'
# width/2 is 0.075, so top corners at Y == 0.075
base = base.vertices("Y == {0:.6f} & abs(X) > 0.01".format(width/2)).fillet(fillet_radius)
solid = base.extrude(height)
x1 = (length/2) + hole_pad
x2 = -(length/2) - hole_pad
y = width/2
z = (height/2) + hole_pad
hole_centers = [(x1, z), (x2, z)]
result = solid.faces("<Y").workplane(centerOption="CenterOfMass").pushPoints(hole_centers).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")