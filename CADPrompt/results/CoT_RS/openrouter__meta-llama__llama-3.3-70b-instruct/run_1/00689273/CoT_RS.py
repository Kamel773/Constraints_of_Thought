from cadquery import cq

cylinder = cq.Workplane("XY").cylinder(0.325804, 0.651607 / 2)
block = (
    cq.Workplane("XY")
   .rect(0.201998, 0.839006)
   .extrude(0.065161)
   .translate((0, 0.839006 / 2 - 0.651607 / 2, 0.325804 + 0.065161 / 2))
)
whistle = cylinder.union(block)
result = whistle.val().exportStl("CoT_RS.stl")