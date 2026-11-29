import cadquery as cq

cq.Workplane("XY").rect(0.440093, 0.143395).extrude(0.143395).faces("+Z").rect(0.382387, 0.721321).rect(0.440093, 0.143395, forConstruction=True).edges("|Z").fillet(0.1).extrude(0.131228).translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2 + 0.131228/2)).val().exportStl("CoV.stl")