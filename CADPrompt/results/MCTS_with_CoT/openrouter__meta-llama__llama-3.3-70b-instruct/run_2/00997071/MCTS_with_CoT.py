import cadquery as cq
result = (cq.Workplane("XY").rect(0.636792, 0.56638).fillet(0.01) + cq.Workplane("XY").rect(0.636792 + 0.113207*2, 0.141509).fillet(0.01).move(cq.Location(cq.Vector(-0.636792/2 - 0.113207, 0, 0))) + cq.Workplane("XY").rect(0.636792 + 0.113207*2, 0.141509).fillet(0.01).move(cq.Location(cq.Vector(0.636792/2 + 0.113207, 0, 0)))).extrude(0.099057)
try:
    result = result.faces(">Z").hole(cq.Workplane("XY").circle(0.318396/2).extrude(0.1))
except ValueError as e:
    print(f"Error: {e}")
result.val().exportStl("MCTS_with_CoT.stl")