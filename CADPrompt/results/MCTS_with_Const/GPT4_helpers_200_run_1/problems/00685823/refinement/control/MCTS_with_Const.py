import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
cutout_diameter = 0.2625
cutout_radius = cutout_diameter / 2
x_corner = length / 2
y_corner = width / 2
result = cq.Workplane("XY").rect(length, width).extrude(height)
result = result.faces("+Z").workplane(centerOption="CenterOfMass").center(x_corner, y_corner).circle(cutout_radius).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")