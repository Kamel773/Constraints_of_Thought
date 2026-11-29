import cadquery as cq
result = (
  cq.Workplane("XY")
.rect(0.75, 0.199115)
.extrude(0.165929)
.faces("<Z").filter(lambda f: f.Center().y > 0.0995575).rect(0.126106, 0.225664).extrude(-0.165929)
.union(
      cq.Workplane("XY")
    .rect(0.75, 0.199115)
    .extrude(0.165929)
    .faces("<Z").filter(lambda f: f.Center().y < -0.0995575).rect(0.126106, 0.225664).extrude(-0.165929)
    )
.union(
      cq.Workplane("XY")
    .move(0, 0.0995575)
    .rect(0.75, 0.199115)
    .extrude(-0.165929)
    )
).val()
result.exportStl("MCTS_with_Const.stl")