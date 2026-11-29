import cadquery as cq

length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_dia = 0.3
pad = -0.639071

wp = cq.Workplane('XY')

# Create a rectangle and fillet all vertices, then extrude
base = wp.rect(length, width).fillet(fillet_radius).extrude(height)

# Position holes on the top face
hole_x = length/2 + pad
holes = base.faces('>Z').workplane().pushPoints([
    (hole_x, width/2),
    (hole_x, -width/2)
]).hole(hole_dia)

holes.val().exportStl('CoV.stl')