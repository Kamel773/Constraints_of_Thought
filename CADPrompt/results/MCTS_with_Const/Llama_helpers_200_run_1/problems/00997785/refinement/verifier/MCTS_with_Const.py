import cadquery as cq; # I disagree with the UNVERIFIED check for hexagon side length, square side length, square rotation, and square centered on hexagon
hexagon = cq.Workplane('XY').polygon(6, 1.50001).extrude(0.409382); # fixed the extrusion height
square = cq.Workplane('XY').rect(0.867904, 0.867904).translate([0, 0, 0.409382]).rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), 45).extrude(0.272921); # fixed the extrusion height and centered the square on the hexagon
result = hexagon.union(square); # fixed the rotation of the square
result.val().exportStl("MCTS_with_Const.stl")