from cadquery import cq

cylinder = cq.Workplane('XY').cylinder(0.325804, 0.651607 / 2)
rect_block = (
    cq.Workplane('XY')
    .rect(0.201998, 0.839006)
    .extrude(0.065161)
)
assembly = (
    cylinder
    .faces('>Z').workplane(-0.01).center(0, 0.325804 / 2).rect(0.201998, 0.839006).extrude(0.065161 + 0.01)
)
result = assembly.val().exportStl('CoT_RS.stl')