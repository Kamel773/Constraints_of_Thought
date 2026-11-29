import cadquery as cq
# Base square parameters
base_size = 1.3125
base_height = 0.0625
hole_dia = 0.05
hole_offset = (base_size / 2) - 0.1
# Hollow cylinder parameters
outer_dia = 1.0
inner_dia = 0.9375
cyl_height = 0.6875
# Z translation
z_trans = 0.03125
# Create the base square
result = cq.Workplane('XY').rect(base_size, base_size).extrude(base_height)
# Add four holes in the corners
hole_positions = [
    ( hole_offset,  hole_offset),
    ( hole_offset, -hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset)
]
for x, y in hole_positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(hole_dia)
# Create the hollow cylinder, centered on the square
cylinder = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(cyl_height)
)
# Union cylinder with base (so it extends through and above the base)
result = result.union(cylinder.translate((0,0,0)))
# Translate the entire assembly in Z
result = result.translate((0,0,z_trans))
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")