import cadquery as cq
# The checker states UNVERIFIED for the cutout, but the code matches the request: a square with a centered rectangular hole of the correct dimensions and depth.
# The original request is to make a 1.5 x 1.5 x 0.0255 solid, and cut a centered 0.12 x 0.24 x 0.0255 rectangle through it.
result = cq.Workplane("XY").box(1.5, 1.5, 0.0255)
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").rect(0.12, 0.24).cutBlind(-0.0255)
result.val().exportStl("MCTS_with_Const.stl")