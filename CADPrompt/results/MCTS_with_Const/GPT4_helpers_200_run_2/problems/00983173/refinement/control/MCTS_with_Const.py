import cadquery as cq
base_size = 1.3125
base_height = 0.0625
hole_dia = 0.05
hole_offset = (base_size / 2) - 0.1
outer_dia = 1.0
inner_dia = 0.9375
cyl_height = 0.6875
z_trans = 0.03125
# Create the base square
base = cq.Workplane('XY').rect(base_size, base_size).extrude(base_height)
# Add four holes in the corners
hole_positions = [
    ( hole_offset,  hole_offset),
    ( hole_offset, -hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset)
]
base = base.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints(hole_positions).hole(hole_dia)
# Create the hollow cylinder, centered on the square
cylinder = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(cyl_height)
)
# Position the cylinder so it intersects the square in the middle and extends through it (cylinder starts at Z=0, base at Z=0)
# No translation needed; both are centered and base is thinner than cylinder
# Union cylinder with base
assembly = base.union(cylinder)
# Translate the entire assembly in Z
result = assembly.translate((0,0,z_trans))
result.val().exportStl("MCTS_with_Const.stl")
