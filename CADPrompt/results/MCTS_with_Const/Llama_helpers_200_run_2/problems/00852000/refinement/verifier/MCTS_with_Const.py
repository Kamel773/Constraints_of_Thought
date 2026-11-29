import cadquery as cq
# Disagree with: solid_count, top_face_dims, overall_dims, step_height, holes_on_top
result = (
    cq.Workplane("XY")
   .rect(0.830095, 0.830095)
   .extrude(0.1703531)
   .faces("<Z")
   .rect(0.676879, 0.676879)
   .cutThruAll()
   .faces("<Z")
   .circle(0.327945 / 2).extrude(0.105467)
   .union(
        cq.Workplane("XY")
       .circle(0.25606 / 2)
       .extrude(0.094448)
       .translate([0.27657, 0.27657, 0.1703531 - 0.094448])
    )
   .union(
        cq.Workplane("XY")
       .circle(0.25606 / 2)
       .extrude(0.094448)
       .translate([-0.27657, 0.27657, 0.1703531 - 0.094448])
    )
   .union(
        cq.Workplane("XY")
       .circle(0.25606 / 2)
       .extrude(0.094448)
       .translate([0.27657, -0.27657, 0.1703531 - 0.094448])
    )
   .union(
        cq.Workplane("XY")
       .circle(0.25606 / 2)
       .extrude(0.094448)
       .translate([-0.27657, -0.27657, 0.1703531 - 0.094448])
    )
)
result = result.combine()
result.val().exportStl("MCTS_with_Const.stl")