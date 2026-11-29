import cadquery as cq
result = cq.Workplane('XY').rect(0.605769, 0.75).faces('+Z').workplane().moveTo(0.605769/2 + 0.05*0.605769 - 0.375/2, 0).lineTo(0.605769/2 + 0.05*0.605769 + 0.375/2, 0).lineTo(0.605769/2 + 0.05*0.605769 + 0.375/2 + 0.028846, 0.028846).lineTo(0.605769/2 + 0.05*0.605769 - 0.375/2 + 0.028846, 0.028846).close().extrude(0.018035)
result.val().exportStl('CTP.stl')