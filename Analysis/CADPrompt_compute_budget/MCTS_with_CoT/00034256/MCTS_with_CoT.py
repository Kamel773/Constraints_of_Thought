import cadquery as cq

base_length = 0.75
base_width = 0.3
wall_thickness = 0.1
base_height = 0.15
upright_height = 0.45
crossbar_extra_width = 0.45
crossbar_width = base_width + crossbar_extra_width
crossbar_thickness = wall_thickness

# 1. Sketch the U-shape base and extrude
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)
inner_cutout = (
    cq.Workplane("XY")
    .rect(base_length - 2 * wall_thickness, base_width - 2 * wall_thickness)
    .extrude(base_height)
)
result = base.cut(inner_cutout)

# 2. Extrude the U walls upward (above the base)
upright_length = wall_thickness
upright1 = (
    cq.Workplane("XY")
    .moveTo(- (base_length/2 - wall_thickness/2), 0)
    .rect(wall_thickness, base_width)
    .extrude(upright_height - base_height)
)
upright2 = (
    cq.Workplane("XY")
    .moveTo(base_length/2 - wall_thickness/2, 0)
    .rect(wall_thickness, base_width)
    .extrude(upright_height - base_height)
)
result = result.union(upright1.translate((0, 0, base_height))).union(upright2.translate((0, 0, base_height)))

# 3. Add the crossbar to close the open side
crossbar = (
    cq.Workplane("XY")
    .moveTo(base_length/2 - wall_thickness/2, 0)
    .rect(crossbar_thickness, crossbar_width)
    .extrude(crossbar_thickness)
    .translate((0, 0, base_height + upright_height - crossbar_thickness))
)
result = result.union(crossbar)

result.val().exportStl("MCTS_with_CoT.stl")