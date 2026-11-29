import cadquery as cq;
base = cq.Workplane('XY').rect(1.5, 0.75);
base = base.extrude(0.034954);
column = cq.Workplane('XY').rect(0.35911, 0.581568);
column = column.extrude(0.699153);
assembly = base.union(column.translate((0.5 - 0.35911/ 2 - 0.055864, 0, 0)));
assembly = assembly.union(column.translate((0.5 + 0.35911/ 2 + 0.055864, 0, 0)));
result = assembly.translate((0, 0,-0.034954));
result.val().exportStl("MCTS_with_CoT.stl")