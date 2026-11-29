import cadquery as cq

rect_length = 0.875
rect_width = 0.15
extrude_height = 1.5
fillet_radius = 0.25
hole_dia = 0.3
hole_radius = hole_dia / 2
pad = -0.639071

wp = cq.Workplane('XY')
profile = wp.rect(rect_length, rect_width).extrude(extrude_height)
# Select the top edges to fillet
fillet_edges = profile.faces('>Z').edges()  # Edges on the top face
profile = fillet_edges.fillet(fillet_radius)
hole_y = -rect_width/2 + pad
hole_z = extrude_height/2
hole_xs = [(-rect_length/2) + pad, (rect_length/2) + pad]
for hx in hole_xs:
    profile = profile.faces('>Z').workplane(offset=-hole_z).pushPoints([(hx, hole_y)]).hole(hole_dia)
profile.val().exportStl("MCTS_with_CoT.stl")