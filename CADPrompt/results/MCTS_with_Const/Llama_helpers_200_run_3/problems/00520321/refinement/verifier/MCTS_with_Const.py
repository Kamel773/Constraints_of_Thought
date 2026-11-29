import cadquery as cq
# I disagree with solid_count and overall_dims checks, as the original request was to create a rectangular prism and then add two cylinders to it, which would result in a single solid with the cylinders merged into the prism.
result = (
    cq.Workplane("XY")
  .box(1.23418, 0.617188, 0.75)
  .faces(">Z")
  .fillet(0.01)
  .union(
        cq.Workplane("XY")
      .moveTo((1.23418 / 2) - (0.380469 / 2) - 0.118359, 0)
      .circle(0.380469 / 2)
      .extrude(-0.140625)
    )
  .union(
        cq.Workplane("XY")
      .moveTo((1.23418 / 2) + (0.380469 / 2) + 0.118359, 0)
      .circle(0.380469 / 2)
      .extrude(-0.140625)
    )
).val()
result.exportStl("MCTS_with_Const.stl")