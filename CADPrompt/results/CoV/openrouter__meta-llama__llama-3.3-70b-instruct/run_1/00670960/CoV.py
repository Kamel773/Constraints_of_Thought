import cadquery as cq

cq.Workplane('XY').rect(0.75, 0.605769).faces('+Z').workplane().moveTo(-0.605769/2 + 0.375/2 + 0.01, 0).line(0.028846, 0.375/2).line(0, 0.028846).line(-0.028846, -0.375/2).close().extrude(0.018035).val().exportStl('CoV.stl')