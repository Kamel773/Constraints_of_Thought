from cadquery import cq

cube = cq.Workplane("XY").rect(0.747683, 0.747683).extrude(0.747683)

cube_base_length = 0.747683
cube_base_width = 0.747683
cube_base_height = 0.747683

cube_position_x = 0
cube_position_y = 0
cube_position_z = 0

prism_base_length = 0.498375
prism_base_height = 0.498375
prism_extrusion_length = 0.747683

prism = (cq.Workplane("XY")
           .polygon(3, prism_base_length)
           .extrude(prism_extrusion_length))

prism = prism.translate((cube_base_length - prism_base_length, 0, 0))

result = cube.union(prism)

result.val().exportStl("Const.stl")