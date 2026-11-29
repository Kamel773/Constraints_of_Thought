import cadquery as cq
result = cq.Workplane('XY').box(1.5, 0.016304, 1.22283)
holes = [cq.Workplane('XY').circle(0.0652175).extrude(0.016304) for _ in range(3)]
holes[0] = holes[0].translate((0.433378 - 0.5 * 1.5, 0, 0.5 * 1.22283 - 0.5 * 0.195652 * 2))
holes[1] = holes[1].translate((0.433378 - 0.5 * 1.5, 0, 0.5 * 1.22283 - 0.5 * 0.195652))
holes[2] = holes[2].translate((0.433378 - 0.5 * 1.5, 0, 0.5 * 1.22283 + 0.5 * 0.195652))
for hole in holes: result = result.cut(hole)
result.val().exportStl("MCTS_with_CoT.stl")