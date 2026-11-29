import cadquery as cq

length = 1.23418
width = 0.617188
height = 0.75
cyl_diameter = 0.380469
cyl_height = 0.140625
padding = 0.118359
fillet_radius = 0.04

block = cq.Workplane('XY').box(length, width, height)

# Select vertical edges (parallel to Z) without restricting to >Z (which selects only those with positive Z direction and may select none on a symmetric box)
block = block.edges('|Z').fillet(fillet_radius)

cyl_y = 0
cyl_z = -height/2 - cyl_height/2
cyl1_x = -length/2 + padding + cyl_diameter/2
cyl2_x = length/2 - padding - cyl_diameter/2

cyl1 = (
    cq.Workplane('XY')
      .center(cyl1_x, cyl_y)
      .workplane(offset=cyl_z)
      .circle(cyl_diameter/2)
      .extrude(cyl_height)
)

cyl2 = (
    cq.Workplane('XY')
      .center(cyl2_x, cyl_y)
      .workplane(offset=cyl_z)
      .circle(cyl_diameter/2)
      .extrude(cyl_height)
)

result = block.union(cyl1).union(cyl2)

result.val().exportStl("MCTS_with_CoT.stl")