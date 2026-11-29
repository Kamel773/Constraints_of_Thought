from cadquery import cq

cq_with_circular_cutout = (cq.Workplane("XY").cylinder(0.48649, 0.75).faces("+Z").workplane().hole(0.121621621621622))
result = cq_with_circular_cutout.val().exportStl("CoT.stl")