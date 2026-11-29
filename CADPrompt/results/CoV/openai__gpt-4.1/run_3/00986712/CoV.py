import cadquery as cq

length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_dia = 0.3
hole_pad = -0.639071

wp = cq.Workplane('XY')
# Sketch the rectangle and extrude
solid = wp.rect(length, width).extrude(height)
# Fillet only the two corners on one long edge (Y = +width/2)
# Select edges along Y = +width/2
solid = solid.edges('|Y and >Y').fillet(fillet_radius)

# Compute hole centers: both on Y=+width/2 face, at X=+/- (length/2 - abs(hole_pad))
hole_x1 = (length/2) - abs(hole_pad)
hole_x2 = -(length/2) + abs(hole_pad)
hole_y = width/2
hole_z = height/2
holes = [(hole_x1, hole_z), (hole_x2, hole_z)]
# Pick face with the largest Y (top long edge), set origin at Y=+width/2 face, Z=middle
results = solid.faces('>Y').workplane(origin=(0, width/2, 0), centerOption='CenterOfMass').pushPoints(holes).hole(hole_dia)

results.val().exportStl('CoV.stl')