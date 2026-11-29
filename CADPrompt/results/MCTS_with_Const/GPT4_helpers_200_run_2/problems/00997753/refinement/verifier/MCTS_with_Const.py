import cadquery as cq
outer_side = 1.5
outer_fillet = 0.75
height = 0.655147
inner_side = 1.44759
inner_fillet = 0.65
vertical_shift = height / 2.0
if outer_fillet > (outer_side / 2.0):
    outer_fillet = outer_side / 2.0
if inner_fillet > (inner_side / 2.0):
    inner_fillet = inner_side / 2.0
if (outer_side - 2*outer_fillet) < 0:
    outer_fillet = outer_side / 2.0
if (inner_side - 2*inner_fillet) < 0:
    inner_fillet = inner_side / 2.0
g = (outer_side / 2.0) - outer_fillet
# Create extruded outer solid first, then apply fillet
outer = (
    cq.Workplane('XY')
    .rect(outer_side, outer_side)
    .extrude(height)
    .edges().fillet(outer_fillet)
)
ig = (inner_side / 2.0) - inner_fillet
if ig < 0:
    ig = 0
# Make inner profile on top face, cut it through
outer_top = outer.faces('+Z')
inner_profile = (
    outer_top
    .workplane(centerOption='CenterOfMass')
    .rect(inner_side, inner_side)
    .extrude(-height)
    .edges().fillet(inner_fillet)
)
# Cut inner pocket from outer solid
result = outer.cut(inner_profile)
result = result.translate((0, 0, vertical_shift))
result.val().exportStl('MCTS_with_Const.stl')