import cadquery as cq
length = 0.75
width = 0.75
height = 0.1875
leg_thickness = 0.25
fillet_radius = 0.05
wp = cq.Workplane('XY').rect(length, width).extrude(height)
cutout = (
    cq.Workplane('XY')
    .moveTo((length - leg_thickness) / 2, (width - leg_thickness) / 2)
    .rect(length - leg_thickness, width - leg_thickness)
    .extrude(height)
)
result = wp.cut(cutout)
if fillet_radius > 0:
    result = result.edges('|Z').fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")