from cadquery import cq

cylinder = cq.Workplane('XY').cylinder(0.325804, 0.651607 / 2)
block = (cq.Workplane('XY').rect(0.201998, 0.839006).extrude(0.065161))
assembly = cylinder.faces('>Z').workplane().center(0, 0.651607/2 + 0.065161/2).rect(0.201998, 0.839006).extrude(0.065161)
result = cylinder.union(assembly)
result.val().exportStl('CoT.stl')