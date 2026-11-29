import cadquery as cq
length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_padding = -0.639071
wp = cq.Workplane('XY')
rect = wp.rect(length, width).extrude(height)
profile = rect.edges().fillet(fillet_radius)
hole_y = width/2 - 0.01
hole_xs = [
    (length/2) + hole_padding,
    -(length/2) + hole_padding
]
result = profile.faces("<Z").workplane(offset=0)
for hx in hole_xs:
    result = result.pushPoints([(hx, hole_y)]).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")