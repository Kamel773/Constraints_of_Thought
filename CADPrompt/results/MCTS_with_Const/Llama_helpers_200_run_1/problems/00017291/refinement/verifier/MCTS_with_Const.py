import cadquery as cq;
result = cq.Workplane('XY').box(0.747683, 0.747683, 0.747683);
triangular_prism_size = 0.747683 / 4;
triangular_prism = (cq.Workplane('XY').polygon(3, triangular_prism_size).extrude(0.747683)).translate((0.747683 - triangular_prism_size, 0, 0));
result = result.union(triangular_prism);
result.val().exportStl("MCTS_with_Const.stl")