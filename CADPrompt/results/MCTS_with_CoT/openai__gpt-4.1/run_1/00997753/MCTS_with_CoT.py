import cadquery as cq
base_sketch = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.001)
    .edges("|Z")
    .fillet(0.157235)
)
mold_body = base_sketch.faces("<Z").workplane().rect(1.5, 1.5).extrude(0.654147)
mold_body = mold_body.faces("<Z").workplane(centerOption="CenterOfMass").rect(1.44759, 1.44759).extrude(-0.655147)
mold_body = mold_body.translate((0, 0, 0.655147 / 2))
mold_body.val().exportStl("MCTS_with_CoT.stl")